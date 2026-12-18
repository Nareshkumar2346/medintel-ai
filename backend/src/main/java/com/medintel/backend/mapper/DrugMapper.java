package com.medintel.backend.mapper;

import org.springframework.stereotype.Component;

import com.medintel.backend.dto.DrugResponse;
import com.medintel.backend.entity.Drug;

@Component
public class DrugMapper {

    public DrugResponse toResponse(Drug drug) {

        if (drug == null) {
            return null;
        }

        DrugResponse response = new DrugResponse();

        response.setId(drug.getId());
        response.setDrugName(drug.getDrugName());
        response.setGenericName(drug.getGenericName());
        response.setManufacturer(drug.getManufacturer());
        response.setCategory(drug.getCategory());
        response.setDosage(drug.getDosage());
        response.setDescription(drug.getDescription());
        response.setSideEffects(drug.getSideEffects());
        response.setPrecautions(drug.getPrecautions());
        response.setCreatedAt(drug.getCreatedAt());

        return response;
    }
}