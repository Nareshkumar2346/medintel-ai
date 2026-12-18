package com.medintel.backend.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import com.medintel.backend.entity.UserMedication;

@Repository
public interface UserMedicationRepository extends JpaRepository<UserMedication, Long> {
    List<UserMedication> findByUserEmailOrderByCreatedAtDesc(String userEmail);
    boolean existsByUserEmailAndDrugNameIgnoreCase(String userEmail, String drugName);
}
