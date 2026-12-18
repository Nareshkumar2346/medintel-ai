package com.medintel.backend.repository;

import java.util.List;
import java.util.Optional;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import com.medintel.backend.entity.Drug;

@Repository
public interface DrugRepository extends JpaRepository<Drug, Long> {

    List<Drug> findByDrugNameContainingIgnoreCase(String drugName);

    List<Drug> findByCategoryIgnoreCase(String category);

    Optional<Drug> findFirstByDrugNameIgnoreCaseOrNormalizedNameIgnoreCase(String drugName, String normalizedName);

    @org.springframework.data.jpa.repository.Query("SELECT d.id AS id, d.drugName AS drugName, d.genericName AS genericName FROM Drug d ORDER BY d.drugName ASC")
    List<com.medintel.backend.dto.DrugNameProjection> findAllDrugNames();
}