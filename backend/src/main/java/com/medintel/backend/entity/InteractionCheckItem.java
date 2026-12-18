package com.medintel.backend.entity;

import java.time.LocalDateTime;
import jakarta.persistence.*;

@Entity
@Table(name = "interaction_check_items")
public class InteractionCheckItem {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private Long interactionCheckId;
    private Long drug1Id;
    private Long drug2Id;

    private String drug1Name;
    private String drug2Name;

    @Column(nullable = false)
    private String resultState;

    private Long interactionId;
    private LocalDateTime checkedAt;

    public InteractionCheckItem() {
        this.checkedAt = LocalDateTime.now();
    }

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }

    public Long getInteractionCheckId() { return interactionCheckId; }
    public void setInteractionCheckId(Long interactionCheckId) { this.interactionCheckId = interactionCheckId; }

    public Long getDrug1Id() { return drug1Id; }
    public void setDrug1Id(Long drug1Id) { this.drug1Id = drug1Id; }

    public Long getDrug2Id() { return drug2Id; }
    public void setDrug2Id(Long drug2Id) { this.drug2Id = drug2Id; }

    public String getDrug1Name() { return drug1Name; }
    public void setDrug1Name(String drug1Name) { this.drug1Name = drug1Name; }

    public String getDrug2Name() { return drug2Name; }
    public void setDrug2Name(String drug2Name) { this.drug2Name = drug2Name; }

    public String getResultState() { return resultState; }
    public void setResultState(String resultState) { this.resultState = resultState; }

    public Long getInteractionId() { return interactionId; }
    public void setInteractionId(Long interactionId) { this.interactionId = interactionId; }

    public LocalDateTime getCheckedAt() { return checkedAt; }
    public void setCheckedAt(LocalDateTime checkedAt) { this.checkedAt = checkedAt; }
}
