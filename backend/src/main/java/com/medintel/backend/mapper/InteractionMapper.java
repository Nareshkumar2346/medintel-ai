package com.medintel.backend.mapper;

import com.medintel.backend.dto.InteractionResponse;
import com.medintel.backend.entity.DrugInteraction;

public class InteractionMapper {

    private InteractionMapper() {
        // Prevent object creation
    }

    public static InteractionResponse toResponse(DrugInteraction interaction) {

        if (interaction == null) {
            return null;
        }

        InteractionResponse response = new InteractionResponse();

        response.setId(interaction.getId());
        response.setDrug1(interaction.getDrug1());
        response.setDrug2(interaction.getDrug2());
        response.setSeverity(interaction.getSeverity());
        response.setInteraction(interaction.getInteraction());
        response.setRecommendation(interaction.getRecommendation());
        response.setSource(interaction.getSource());
        response.setCreatedAt(interaction.getCreatedAt());

        return response;
    }
}