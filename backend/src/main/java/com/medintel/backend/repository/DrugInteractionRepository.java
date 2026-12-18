package com.medintel.backend.repository;

import java.util.Optional;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import com.medintel.backend.entity.DrugInteraction;

@Repository
public interface DrugInteractionRepository extends JpaRepository<DrugInteraction, Long> {

    Optional<DrugInteraction> findByDrug1IgnoreCaseAndDrug2IgnoreCase(String drug1, String drug2);

    @Query("SELECT di FROM DrugInteraction di WHERE (LOWER(di.drug1) = LOWER(:d1) AND LOWER(di.drug2) = LOWER(:d2)) OR (LOWER(di.drug1) = LOWER(:d2) AND LOWER(di.drug2) = LOWER(:d1)) ORDER BY di.id DESC")
    java.util.List<DrugInteraction> findInteractionBidirectional(@Param("d1") String d1, @Param("d2") String d2);
}