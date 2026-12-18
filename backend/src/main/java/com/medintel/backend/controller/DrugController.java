package com.medintel.backend.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import com.medintel.backend.dto.DrugResponse;
import com.medintel.backend.entity.Drug;
import com.medintel.backend.mapper.DrugMapper;
import com.medintel.backend.response.ApiResponse;
import com.medintel.backend.service.DrugService;

import jakarta.validation.Valid;

@RestController
@RequestMapping("/api/drugs")
public class DrugController {

	@Autowired
	private DrugService drugService;

	@Autowired
	private DrugMapper drugMapper;

	// Add Drug
	@PostMapping
	public ResponseEntity<ApiResponse<DrugResponse>> addDrug(@Valid @RequestBody Drug drug) {

		Drug savedDrug = drugService.addDrug(drug);

		return ResponseEntity.ok(new ApiResponse<>(true, "Drug added successfully", drugMapper.toResponse(savedDrug)));
	}

	// Get All Drugs
	@GetMapping
	public ResponseEntity<ApiResponse<List<DrugResponse>>> getAllDrugs() {

		List<DrugResponse> drugs = drugService.getAllDrugs().stream().map(drugMapper::toResponse).toList();

		return ResponseEntity.ok(new ApiResponse<>(true, "Drugs fetched successfully", drugs));
	}

	// Get Drug Names (Lightweight catalog)
	@GetMapping("/names")
	public ResponseEntity<ApiResponse<List<com.medintel.backend.dto.DrugNameProjection>>> getDrugNames() {
		List<com.medintel.backend.dto.DrugNameProjection> drugNames = drugService.getAllDrugNames();
		return ResponseEntity.ok(new ApiResponse<>(true, "Drug names fetched successfully", drugNames));
	}

	// Get Drug By ID
	@GetMapping("/{id}")
	public ResponseEntity<ApiResponse<DrugResponse>> getDrugById(@PathVariable Long id) {

		DrugResponse drug = drugMapper.toResponse(drugService.getDrugById(id));

		return ResponseEntity.ok(new ApiResponse<>(true, "Drug fetched successfully", drug));
	}

	// Update Drug
	@PutMapping("/{id}")
	public ResponseEntity<ApiResponse<DrugResponse>> updateDrug(@PathVariable Long id, @Valid @RequestBody Drug drug) {

		DrugResponse updatedDrug = drugMapper.toResponse(drugService.updateDrug(id, drug));

		return ResponseEntity.ok(new ApiResponse<>(true, "Drug updated successfully", updatedDrug));
	}

	// Delete Drug
	@DeleteMapping("/{id}")
	public ResponseEntity<ApiResponse<String>> deleteDrug(@PathVariable Long id) {

		drugService.deleteDrug(id);

		return ResponseEntity.ok(new ApiResponse<>(true, "Drug deleted successfully", null));
	}

	// Search Drug
	@GetMapping("/search")
	public ResponseEntity<ApiResponse<List<DrugResponse>>> searchDrug(@RequestParam String name) {

		List<DrugResponse> drugs = drugService.searchDrug(name).stream().map(drugMapper::toResponse).toList();

		return ResponseEntity.ok(new ApiResponse<>(true, "Search completed", drugs));
	}

	@GetMapping("/{id}/explain")
	public ResponseEntity<ApiResponse<String>> explainDrug(
	        @PathVariable Long id) {

	    return ResponseEntity.ok(
	            new ApiResponse<>(
	                    true,
	                    "Drug explanation generated successfully",
	                    drugService.explainDrug(id)
	            )
	    );
	}
}