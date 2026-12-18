package com.medintel.backend.service;

import java.util.List;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import com.medintel.backend.dto.DrugAIRequest;
import com.medintel.backend.entity.Drug;
import com.medintel.backend.exception.ResourceNotFoundException;
import com.medintel.backend.repository.DrugRepository;

@Service
public class DrugService {

    private static final Logger logger =
            LoggerFactory.getLogger(DrugService.class);

    @Autowired
    private DrugRepository drugRepository;
    @Autowired
    private AIService aiService;

    // Add Drug
    public Drug addDrug(Drug drug) {

        logger.info("Adding new drug: {}", drug.getDrugName());

        Drug savedDrug = drugRepository.save(drug);

        logger.info("Drug saved successfully. ID: {}", savedDrug.getId());

        return savedDrug;
    }

    public String explainDrug(Long id) {

        Drug drug = getDrugById(id);

        DrugAIRequest request = new DrugAIRequest();

        request.setDrugName(drug.getDrugName());
        request.setGenericName(drug.getGenericName());
        request.setManufacturer(drug.getManufacturer());
        request.setCategory(drug.getCategory());
        request.setDosage(drug.getDosage());
        request.setDescription(drug.getDescription());
        request.setSideEffects(drug.getSideEffects());
        request.setPrecautions(drug.getPrecautions());

        return aiService.explainDrug(request);
    }

    // Get All Drugs
    public List<Drug> getAllDrugs() {

        logger.info("Fetching all drugs");

        return drugRepository.findAll();
    }

    // Get All Drug Names (Lightweight projection)
    public List<com.medintel.backend.dto.DrugNameProjection> getAllDrugNames() {
        logger.info("Fetching all drug names (lightweight)");
        return drugRepository.findAllDrugNames();
    }

    // Get Drug By ID
    public Drug getDrugById(Long id) {

        logger.info("Fetching drug with ID: {}", id);

        return drugRepository.findById(id)
                .orElseThrow(() -> {
                    logger.warn("Drug not found with ID: {}", id);
                    return new ResourceNotFoundException(
                            "Drug not found with ID: " + id);
                });
    }

    // Update Drug
    public Drug updateDrug(Long id, Drug updatedDrug) {

        logger.info("Updating drug with ID: {}", id);

        Drug drug = drugRepository.findById(id)
                .orElseThrow(() -> {
                    logger.warn("Drug not found with ID: {}", id);
                    return new ResourceNotFoundException(
                            "Drug not found with ID: " + id);
                });

        drug.setDrugName(updatedDrug.getDrugName());
        drug.setGenericName(updatedDrug.getGenericName());
        drug.setManufacturer(updatedDrug.getManufacturer());
        drug.setCategory(updatedDrug.getCategory());
        drug.setDosage(updatedDrug.getDosage());
        drug.setDescription(updatedDrug.getDescription());
        drug.setSideEffects(updatedDrug.getSideEffects());
        drug.setPrecautions(updatedDrug.getPrecautions());

        Drug savedDrug = drugRepository.save(drug);

        logger.info("Drug updated successfully. ID: {}", savedDrug.getId());

        return savedDrug;
    }

    // Delete Drug
    public void deleteDrug(Long id) {

        logger.info("Deleting drug with ID: {}", id);

        if (!drugRepository.existsById(id)) {
            logger.warn("Delete failed. Drug not found with ID: {}", id);
            throw new ResourceNotFoundException(
                    "Drug not found with ID: " + id);
        }

        drugRepository.deleteById(id);

        logger.info("Drug deleted successfully. ID: {}", id);
    }

    // Search Drug
    public List<Drug> searchDrug(String name) {

        logger.info("Searching drugs with keyword: {}", name);

        List<Drug> drugs =
                drugRepository.findByDrugNameContainingIgnoreCase(name);

        logger.info("Found {} drug(s) for keyword '{}'",
                drugs.size(), name);

        return drugs;
    }
}