package com.medintel.backend.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import com.medintel.backend.dto.PasswordChangeRequest;
import com.medintel.backend.dto.UserResponse;
import com.medintel.backend.dto.UserUpdateRequest;
import com.medintel.backend.entity.User;
import com.medintel.backend.mapper.UserMapper;
import com.medintel.backend.response.ApiResponse;
import com.medintel.backend.service.UserService;

import jakarta.validation.Valid;

@RestController
@RequestMapping("/api/users")
public class UserController {

    @Autowired
    private UserService userService;

    @Autowired
    private UserMapper userMapper;

    private void verifyCallerOrAdmin(String targetEmail, String actionDescription) {
        Authentication auth = SecurityContextHolder.getContext().getAuthentication();
        if (auth == null || !auth.isAuthenticated()) {
            throw new AccessDeniedException("Authentication required to " + actionDescription);
        }
        boolean isAdmin = auth.getAuthorities().stream()
                .anyMatch(a -> a.getAuthority().equals("ROLE_ADMIN"));
        if (!isAdmin && (targetEmail == null || !targetEmail.equalsIgnoreCase(auth.getName()))) {
            throw new AccessDeniedException("You do not have permission to " + actionDescription);
        }
    }

    private void verifyAdminOnly(String actionDescription) {
        Authentication auth = SecurityContextHolder.getContext().getAuthentication();
        if (auth == null || !auth.isAuthenticated()) {
            throw new AccessDeniedException("Authentication required to " + actionDescription);
        }
        boolean isAdmin = auth.getAuthorities().stream()
                .anyMatch(a -> a.getAuthority().equals("ROLE_ADMIN"));
        if (!isAdmin) {
            throw new AccessDeniedException("Administrator role required to " + actionDescription);
        }
    }

    // Get All Users (Admin only)
    @GetMapping
    public ResponseEntity<ApiResponse<List<UserResponse>>> getAllUsers() {
        verifyAdminOnly("fetch all user accounts");

        List<UserResponse> users =
                userService.getAllUsers()
                        .stream()
                        .map(userMapper::toResponse)
                        .toList();

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Users fetched successfully",
                        users
                )
        );
    }

    // Get User By ID
    @GetMapping("/{id}")
    public ResponseEntity<ApiResponse<UserResponse>> getUserById(
            @PathVariable Long id) {

        User user = userService.getUserById(id);
        verifyCallerOrAdmin(user.getEmail(), "view user account details");

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "User fetched successfully",
                        userMapper.toResponse(user)
                )
        );
    }

    // Get User By Email
    @GetMapping("/email")
    public ResponseEntity<ApiResponse<UserResponse>> getUserByEmail(
            @RequestParam String email) {

        verifyCallerOrAdmin(email, "view profile details for this email");
        User user = userService.getUserByEmail(email);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "User fetched successfully",
                        userMapper.toResponse(user)
                )
        );
    }

    // Update User Profile
    @PutMapping("/{id}")
    public ResponseEntity<ApiResponse<UserResponse>> updateUser(
            @PathVariable Long id,
            @Valid @RequestBody UserUpdateRequest user) {

        User existingUser = userService.getUserById(id);
        verifyCallerOrAdmin(existingUser.getEmail(), "update this profile");

        User updatedUser = userService.updateUser(id, user);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "User updated successfully",
                        userMapper.toResponse(updatedUser)
                )
        );
    }

    // Change Password
    @PostMapping("/change-password")
    public ResponseEntity<ApiResponse<String>> changePassword(
            @Valid @RequestBody PasswordChangeRequest request) {

        verifyCallerOrAdmin(request.getEmail(), "change password for this user");

        userService.changePassword(
                request.getEmail(),
                request.getOldPassword(),
                request.getNewPassword()
        );

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Password changed successfully",
                        "Password changed successfully."
                )
        );
    }

    // Delete User (Admin only)
    @DeleteMapping("/{id}")
    public ResponseEntity<ApiResponse<String>> deleteUser(
            @PathVariable Long id) {

        verifyAdminOnly("delete user accounts");
        userService.deleteUser(id);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "User deleted successfully",
                        "User deleted successfully."
                )
        );
    }
}
