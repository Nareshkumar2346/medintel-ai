package com.medintel.backend.service;

import java.util.List;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;

import com.medintel.backend.dto.UserUpdateRequest;
import com.medintel.backend.entity.User;
import com.medintel.backend.exception.ResourceNotFoundException;
import com.medintel.backend.repository.UserRepository;
import com.medintel.backend.util.JwtService;

@Service
public class UserService {

	private static final Logger logger = LoggerFactory.getLogger(UserService.class);

	@Autowired
	private UserRepository userRepository;

	@Autowired
	private PasswordEncoder passwordEncoder;

	@Autowired
	private JwtService jwtService;

	// Register User
	public User registerUser(User user) {

		logger.info("Registering user with email: {}", user.getEmail());

		if (userRepository.existsByEmail(user.getEmail())) {
			logger.warn("Registration failed. Email already exists: {}", user.getEmail());
			throw new RuntimeException("Email already registered.");
		}

		user.setPassword(passwordEncoder.encode(user.getPassword()));
		user.setRole("USER"); // Enforce default user role to prevent privilege escalation

		User savedUser = userRepository.save(user);

		logger.info("User registered successfully. ID: {}", savedUser.getId());

		return savedUser;
	}

	// Get All Users
	public List<User> getAllUsers() {

		logger.info("Fetching all users");

		return userRepository.findAll();
	}

	// Get User By ID
	public User getUserById(Long id) {

		logger.info("Fetching user with ID: {}", id);

		return userRepository.findById(id).orElseThrow(() -> {
			logger.warn("User not found with ID: {}", id);
			return new ResourceNotFoundException("User not found with ID: " + id);
		});
	}

	// Get User By Email
	public User getUserByEmail(String email) {

		logger.info("Fetching user with email: {}", email);

		return userRepository.findByEmail(email).orElseThrow(() -> {
			logger.warn("User not found with email: {}", email);
			return new ResourceNotFoundException("User not found with email: " + email);
		});
	}

	// Update User
	public User updateUser(Long id, UserUpdateRequest updatedUser) {

	    logger.info("Updating user with ID: {}", id);

	    User existingUser = getUserById(id);

	    existingUser.setFullName(updatedUser.getFullName());
	    existingUser.setEmail(updatedUser.getEmail());

	    User savedUser = userRepository.save(existingUser);

	    logger.info("User updated successfully. ID: {}", savedUser.getId());

	    return savedUser;
	}

	// Change Password
	public void changePassword(String email, String oldPassword, String newPassword) {
		logger.info("Changing password for user email: {}", email);

		User user = getUserByEmail(email);

		if (!passwordEncoder.matches(oldPassword, user.getPassword())) {
			logger.warn("Invalid current password for email: {}", email);
			throw new RuntimeException("Current password does not match.");
		}

		user.setPassword(passwordEncoder.encode(newPassword));
		userRepository.save(user);

		logger.info("Password updated successfully for email: {}", email);
	}

	// Delete User
	public void deleteUser(Long id) {

		logger.info("Deleting user with ID: {}", id);

		User existingUser = getUserById(id);

		userRepository.delete(existingUser);

		logger.info("User deleted successfully. ID: {}", id);
	}

	// Login
	public String login(String email, String password) {

		logger.info("Login attempt for email: {}", email);

		User user = userRepository.findByEmail(email).orElseThrow(() -> {
			logger.warn("Login failed. User not found: {}", email);
			return new ResourceNotFoundException("User not found with email: " + email);
		});

		if (!passwordEncoder.matches(password, user.getPassword())) {
			logger.warn("Invalid password for email: {}", email);
			throw new RuntimeException("Invalid password.");
		}

		String token =
		        jwtService.generateToken(
		                user.getEmail(),
		                user.getRole()
		        );
		logger.info("Login successful for email: {}", email);

		return token;
	}

	@jakarta.annotation.PostConstruct
	public void initDefaultAdmin() {
		try {
			boolean adminExists = userRepository.findAll().stream()
					.anyMatch(u -> "ADMIN".equalsIgnoreCase(u.getRole()));

			if (adminExists) {
				logger.info("Administrative account(s) already exist. Skipping default admin initialization.");
				return;
			}

			String initAdminEmail = System.getenv("MEDINTEL_INITIAL_ADMIN_EMAIL");
			String initAdminPassword = System.getenv("MEDINTEL_INITIAL_ADMIN_PASSWORD");

			if (initAdminEmail == null || initAdminEmail.isBlank()
					|| initAdminPassword == null || initAdminPassword.isBlank()) {
				logger.warn("SECURITY NOTICE: Zero administrative accounts exist in database. "
						+ "Set MEDINTEL_INITIAL_ADMIN_EMAIL and MEDINTEL_INITIAL_ADMIN_PASSWORD to seed an initial administrator.");
				return;
			}

			logger.info("Seeding initial administrator account from configured environment variables.");
			User newAdmin = new User();
			newAdmin.setEmail(initAdminEmail.trim());
			newAdmin.setFullName("System Administrator");
			newAdmin.setPassword(passwordEncoder.encode(initAdminPassword));
			newAdmin.setRole("ADMIN");
			userRepository.save(newAdmin);
			logger.info("Initial administrator account seeded successfully.");
		} catch (Exception e) {
			logger.error("Error checking administrative accounts: {}", e.getMessage());
		}
	}
}