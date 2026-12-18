package com.medintel.backend.controller;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.client.RestTemplate;

import com.medintel.backend.dto.DrugResponse;
import com.medintel.backend.dto.UserResponse;
import com.medintel.backend.entity.Drug;
import com.medintel.backend.mapper.DrugMapper;
import com.medintel.backend.mapper.UserMapper;
import com.medintel.backend.repository.DrugInteractionRepository;
import com.medintel.backend.repository.DrugRepository;
import com.medintel.backend.repository.UserRepository;
import com.medintel.backend.response.ApiResponse;
import com.medintel.backend.service.DrugService;
import com.medintel.backend.service.UserService;

import io.swagger.v3.oas.annotations.security.SecurityRequirement;
import jakarta.validation.Valid;

@RestController
@RequestMapping("/api/admin")
@SecurityRequirement(name = "bearerAuth")
public class AdminController {

    // =========================
    // SERVICES & REPOSITORIES
    // =========================

    @Autowired
    private UserService userService;

    @Autowired
    private UserMapper userMapper;

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private DrugService drugService;

    @Autowired
    private DrugMapper drugMapper;

    @Autowired
    private DrugRepository drugRepository;

    @Autowired
    private DrugInteractionRepository interactionRepository;

    @Autowired
    private RestTemplate restTemplate;

    // =========================
    // SYSTEM STATS & MONITORING
    // =========================

    @GetMapping("/stats")
    public ResponseEntity<ApiResponse<Map<String, Object>>> getAdminStats() {
        Map<String, Object> stats = new HashMap<>();

        long totalUsers = userRepository.count();
        long totalDrugs = drugRepository.count();
        long totalInteractions = interactionRepository.count();

        String aiStatus = "DOWN";
        try {
            @SuppressWarnings("unchecked")
            Map<String, Object> health = restTemplate.getForObject("http://127.0.0.1:8000/health", Map.class);
            if (health != null && "UP".equals(health.get("status"))) {
                Object provider = health.get("provider");
                Object model = health.get("model");
                aiStatus = "UP (" + (provider != null ? provider : "Local") + " - " + (model != null ? model : "Qwen2.5-3B") + ")";
            }
        } catch (Exception e) {
            aiStatus = "DOWN (FastAPI Offline)";
        }

        stats.put("totalUsers", totalUsers);
        stats.put("totalDrugs", totalDrugs);
        stats.put("totalInteractions", totalInteractions);
        stats.put("backendStatus", "UP");
        stats.put("databaseStatus", "UP (PostgreSQL)");
        stats.put("aiServiceStatus", aiStatus);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Admin statistics retrieved successfully",
                        stats
                )
        );
    }

    // =========================
    // USER MANAGEMENT
    // =========================

    @GetMapping("/users")
    public ResponseEntity<ApiResponse<List<UserResponse>>> getAllUsers() {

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

    @GetMapping("/users/{id}")
    public ResponseEntity<ApiResponse<UserResponse>> getUserById(
            @PathVariable Long id) {

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "User fetched successfully",
                        userMapper.toResponse(
                                userService.getUserById(id)
                        )
                )
        );
    }

    @DeleteMapping("/users/{id}")
    public ResponseEntity<ApiResponse<String>> deleteUser(
            @PathVariable Long id) {

        userService.deleteUser(id);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "User deleted successfully",
                        "User deleted successfully."
                )
        );
    }

    // =========================
    // DRUG MANAGEMENT
    // =========================

    @GetMapping("/drugs")
    public ResponseEntity<ApiResponse<List<DrugResponse>>> getAllDrugs() {

        List<DrugResponse> drugs =
                drugService.getAllDrugs()
                        .stream()
                        .map(drugMapper::toResponse)
                        .toList();

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Drugs fetched successfully",
                        drugs
                )
        );
    }

    @GetMapping("/drugs/{id}")
    public ResponseEntity<ApiResponse<DrugResponse>> getDrugById(
            @PathVariable Long id) {

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Drug fetched successfully",
                        drugMapper.toResponse(
                                drugService.getDrugById(id)
                        )
                )
        );
    }

    @PostMapping("/drugs")
    public ResponseEntity<ApiResponse<DrugResponse>> addDrug(
            @Valid @RequestBody Drug drug) {

        Drug savedDrug = drugService.addDrug(drug);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Drug added successfully",
                        drugMapper.toResponse(savedDrug)
                )
        );
    }

    @PutMapping("/drugs/{id}")
    public ResponseEntity<ApiResponse<DrugResponse>> updateDrug(
            @PathVariable Long id,
            @Valid @RequestBody Drug drug) {

        Drug updatedDrug = drugService.updateDrug(id, drug);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Drug updated successfully",
                        drugMapper.toResponse(updatedDrug)
                )
        );
    }

    @DeleteMapping("/drugs/{id}")
    public ResponseEntity<ApiResponse<String>> deleteDrug(
            @PathVariable Long id) {

        drugService.deleteDrug(id);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Drug deleted successfully",
                        "Drug deleted successfully."
                )
        );
    }
}