package com.medintel.backend.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import com.medintel.backend.dto.InteractionCheckResultDTO;
import com.medintel.backend.dto.InteractionRequest;
import com.medintel.backend.dto.InteractionResponse;
import com.medintel.backend.entity.DrugInteraction;
import com.medintel.backend.mapper.InteractionMapper;
import com.medintel.backend.response.ApiResponse;
import com.medintel.backend.service.DrugInteractionService;

import jakarta.validation.Valid;

@RestController
@RequestMapping("/api/interactions")
@CrossOrigin(origins = "*")
public class DrugInteractionController {

    @Autowired
    private DrugInteractionService interactionService;

    // Add Interaction
    @PostMapping
    public ResponseEntity<ApiResponse<InteractionResponse>> addInteraction(
            @Valid @RequestBody DrugInteraction interaction) {

        DrugInteraction savedInteraction = interactionService.addInteraction(interaction);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Interaction added successfully",
                        InteractionMapper.toResponse(savedInteraction)
                )
        );
    }

    // Get All Interactions
    @GetMapping
    public ResponseEntity<ApiResponse<List<InteractionResponse>>> getAllInteractions() {

        List<InteractionResponse> response = interactionService.getAllInteractions()
                .stream()
                .map(InteractionMapper::toResponse)
                .toList();

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Interactions fetched successfully",
                        response
                )
        );
    }

    // Get Interaction By ID
    @GetMapping("/{id}")
    public ResponseEntity<ApiResponse<InteractionResponse>> getInteractionById(
            @PathVariable Long id) {

        DrugInteraction interaction = interactionService.getInteractionById(id);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Interaction fetched successfully",
                        InteractionMapper.toResponse(interaction)
                )
        );
    }

    // Check Drug Interaction (GET) — Returns Structured Status DTO
    @GetMapping("/check")
    public ResponseEntity<ApiResponse<InteractionCheckResultDTO>> checkInteractionGet(
            @RequestParam String drug1,
            @RequestParam String drug2) {

        InteractionCheckResultDTO checkResult = interactionService.evaluateInteraction(drug1, drug2);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        checkResult.getMessage(),
                        checkResult
                )
        );
    }

    // Check Drug Interaction (POST) — Returns Structured Status DTO
    @PostMapping("/check")
    public ResponseEntity<ApiResponse<InteractionCheckResultDTO>> checkInteractionPost(
            @RequestBody InteractionRequest request) {

        String d1 = request.getDrug1() != null ? request.getDrug1() : request.getDrugA();
        String d2 = request.getDrug2() != null ? request.getDrug2() : request.getDrugB();

        InteractionCheckResultDTO checkResult = interactionService.evaluateInteraction(d1, d2);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        checkResult.getMessage(),
                        checkResult
                )
        );
    }

    // Explain Drug Interaction using AI
    @GetMapping("/explain")
    public ResponseEntity<ApiResponse<String>> explainInteractionGet(
            @RequestParam String drug1,
            @RequestParam String drug2) {

        String explanation = interactionService.getInteractionExplanation(drug1, drug2);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Interaction explanation generated successfully",
                        explanation
                )
        );
    }

    @PostMapping("/explain")
    public ResponseEntity<ApiResponse<String>> explainInteractionPost(
            @RequestBody InteractionRequest request) {

        String d1 = request.getDrug1() != null ? request.getDrug1() : request.getDrugA();
        String d2 = request.getDrug2() != null ? request.getDrug2() : request.getDrugB();

        String explanation = interactionService.getInteractionExplanation(d1, d2);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Interaction explanation generated successfully",
                        explanation
                )
        );
    }

    // Update Interaction
    @PutMapping("/{id}")
    public ResponseEntity<ApiResponse<InteractionResponse>> updateInteraction(
            @PathVariable Long id,
            @Valid @RequestBody DrugInteraction interaction) {

        DrugInteraction updatedInteraction = interactionService.updateInteraction(id, interaction);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Interaction updated successfully",
                        InteractionMapper.toResponse(updatedInteraction)
                )
        );
    }

    // Delete Interaction
    @DeleteMapping("/{id}")
    public ResponseEntity<ApiResponse<String>> deleteInteraction(
            @PathVariable Long id) {

        interactionService.deleteInteraction(id);

        return ResponseEntity.ok(
                new ApiResponse<>(
                        true,
                        "Interaction deleted successfully",
                        "Interaction deleted successfully."
                )
        );
    }
}