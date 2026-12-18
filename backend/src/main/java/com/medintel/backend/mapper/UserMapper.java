package com.medintel.backend.mapper;

import org.springframework.stereotype.Component;

import com.medintel.backend.dto.UserResponse;
import com.medintel.backend.entity.User;

@Component
public class UserMapper {

    public UserResponse toResponse(User user) {

        if (user == null) {
            return null;
        }

        UserResponse response = new UserResponse();

        response.setId(user.getId());
        response.setFullName(user.getFullName());
        response.setEmail(user.getEmail());
        response.setRole(user.getRole());

        return response;
    }
}