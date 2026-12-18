package com.medintel.backend.controller;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import com.medintel.backend.dto.LoginRequest;
import com.medintel.backend.dto.LoginResponse;
import com.medintel.backend.dto.UserResponse;
import com.medintel.backend.entity.User;
import com.medintel.backend.mapper.UserMapper;
import com.medintel.backend.response.ApiResponse;
import com.medintel.backend.service.UserService;

import jakarta.validation.Valid;

@RestController
@RequestMapping("/api/auth")
@CrossOrigin(
        origins = "http://localhost:5173",
        allowedHeaders = "*",
        methods = {
                RequestMethod.GET,
                RequestMethod.POST,
                RequestMethod.PUT,
                RequestMethod.DELETE,
                RequestMethod.OPTIONS
        }
)
public class AuthController {

    @Autowired
    private UserService userService;

    @Autowired
    private UserMapper userMapper;

    // Register User
    @PostMapping("/register")
    public ResponseEntity<ApiResponse<UserResponse>> registerUser(
            @Valid @RequestBody User user) {

        User savedUser = userService.registerUser(user);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "User registered successfully",
                        userMapper.toResponse(savedUser)
                )
        );
    }

    // Login
    @PostMapping("/login")
    public ResponseEntity<ApiResponse<LoginResponse>> login(
            @RequestBody LoginRequest request) {

        String token =
                userService.login(
                        request.getEmail(),
                        request.getPassword()
                );

        LoginResponse response =
                new LoginResponse(
                        token,
                        "Login Successful"
                );

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Login Successful",
                        response
                )
        );
    }
}
