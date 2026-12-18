package com.medintel.backend.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import com.medintel.backend.entity.UserMedication;
import com.medintel.backend.exception.ResourceNotFoundException;
import com.medintel.backend.repository.UserMedicationRepository;
import com.medintel.backend.response.ApiResponse;

import jakarta.validation.Valid;

@RestController
@RequestMapping("/api/user-medications")
@CrossOrigin(origins = "*")
public class UserMedicationController {

    @Autowired
    private UserMedicationRepository userMedicationRepository;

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

    @GetMapping
    public ResponseEntity<ApiResponse<List<UserMedication>>> getUserCabinet(@RequestParam String email) {
        verifyCallerOrAdmin(email, "view this medication cabinet");

        List<UserMedication> list = userMedicationRepository.findByUserEmailOrderByCreatedAtDesc(email);
        return ResponseEntity.ok(new ApiResponse<>(true, "User cabinet retrieved successfully", list));
    }

    @PostMapping
    public ResponseEntity<ApiResponse<UserMedication>> addToCabinet(@Valid @RequestBody UserMedication medication) {
        verifyCallerOrAdmin(medication.getUserEmail(), "add medications to this cabinet");

        if (userMedicationRepository.existsByUserEmailAndDrugNameIgnoreCase(medication.getUserEmail(), medication.getDrugName())) {
            return ResponseEntity.badRequest().body(new ApiResponse<>(false, "Medication is already saved in your cabinet.", null));
        }

        UserMedication saved = userMedicationRepository.save(medication);
        return ResponseEntity.ok(new ApiResponse<>(true, "Medication saved to cabinet successfully", saved));
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<ApiResponse<String>> removeFromCabinet(@PathVariable Long id) {
        UserMedication med = userMedicationRepository.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException("Medication record not found with ID: " + id));

        verifyCallerOrAdmin(med.getUserEmail(), "remove medications from this cabinet");

        userMedicationRepository.delete(med);
        return ResponseEntity.ok(new ApiResponse<>(true, "Medication removed from cabinet successfully", "Deleted successfully."));
    }
}
