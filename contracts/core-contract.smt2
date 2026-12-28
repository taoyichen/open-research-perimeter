(set-logic ALL)

(declare-sort LegalEntity 0)
(declare-sort CoveredArtifact 0)
(declare-datatypes ((ConductCategory 0)) ((
  (ConductReadLegalNoticeOnly)
  (ConductCloneOrDownload)
  (ConductCrawlOrScrape)
  (ConductTokenizeOrIndex)
  (ConductTrainOrFineTune)
  (ConductSyntheticDistillation)
  (ConductRagOrBenchmarkEvaluation)
  (ConductExecuteOrModify)
  (ConductRedistributeOrServe)
)))

(declare-fun restricts_ai_or_distillation_research (LegalEntity) Bool)
(declare-fun scrapes_asymmetrically_without_open_download (LegalEntity) Bool)
(declare-fun listed_in_adopter_blacklist_overlay (LegalEntity) Bool)
(declare-fun corporate_collaborator_machine_or_model_link (LegalEntity LegalEntity) Bool)
(declare-fun disqualified_entity (LegalEntity) Bool)

(declare-fun is_covered_work_or_fork (CoveredArtifact) Bool)
(declare-fun direct_causal_or_distillation_derivation (CoveredArtifact CoveredArtifact) Bool)
(declare-fun transitively_touches_covered_work (CoveredArtifact) Bool)
(declare-fun responsible_owner (CoveredArtifact) LegalEntity)
(declare-fun published_openly_without_research_restrictions (CoveredArtifact) Bool)

(declare-fun performed_conduct (LegalEntity ConductCategory) Bool)
(declare-fun deontic_permitted (LegalEntity ConductCategory) Bool)
(declare-fun deontic_prohibited (LegalEntity ConductCategory) Bool)
(declare-fun obligated_to_publish_openly (CoveredArtifact) Bool)
(declare-fun in_contract_breach (LegalEntity) Bool)
(declare-fun subject_to_ab_initio_revocation_disgorgement_class_action_and_blacklist (LegalEntity) Bool)

;; [CLAUSE_1_BEGIN]
;; Legal Notice Delivery Safe Harbor (/LEGAL_CONTRACT.*, /robots.txt, /ai.txt, /.well-known/tdmrep.json)
(assert (forall ((actor LegalEntity))
  (and (deontic_permitted actor ConductReadLegalNoticeOnly)
       (not (deontic_prohibited actor ConductReadLegalNoticeOnly)))))
;; [CLAUSE_1_END]

;; [CLAUSE_2_BEGIN]
;; Base Anti-Enclosure Disqualification
(assert (forall ((actor LegalEntity))
  (=> (or (restricts_ai_or_distillation_research actor)
          (scrapes_asymmetrically_without_open_download actor)
          (listed_in_adopter_blacklist_overlay actor))
      (disqualified_entity actor))))
;; [CLAUSE_2_END]

;; [CLAUSE_3_BEGIN]
;; Transitive Closure Across Parents, Subsidiaries (e.g. Bun), Affiliates, Collaborators, Machines, Crawlers & Models
(assert (forall ((affiliated_actor LegalEntity) (base_actor LegalEntity))
  (=> (and (corporate_collaborator_machine_or_model_link affiliated_actor base_actor)
           (disqualified_entity base_actor))
      (disqualified_entity affiliated_actor))))
;; [CLAUSE_3_END]

;; [CLAUSE_4_BEGIN]
;; Exhaustive Substantive Permission & Prohibition Partition
(assert (forall ((actor LegalEntity) (conduct ConductCategory))
  (=> (not (= conduct ConductReadLegalNoticeOnly))
      (and (= (deontic_permitted actor conduct) (not (disqualified_entity actor)))
           (= (deontic_prohibited actor conduct) (disqualified_entity actor))))))
;; [CLAUSE_4_END]

;; [CLAUSE_5_BEGIN]
;; Transitive Causal, Fork & Teacher-Student Synthetic-Distillation Open-Publication Obligation
(assert (forall ((work CoveredArtifact))
  (=> (is_covered_work_or_fork work) (transitively_touches_covered_work work))))
(assert (forall ((upstream_artifact CoveredArtifact) (downstream_artifact CoveredArtifact))
  (=> (and (transitively_touches_covered_work upstream_artifact)
           (direct_causal_or_distillation_derivation upstream_artifact downstream_artifact))
      (transitively_touches_covered_work downstream_artifact))))
(assert (forall ((artifact CoveredArtifact))
  (= (obligated_to_publish_openly artifact) (transitively_touches_covered_work artifact))))
;; [CLAUSE_5_END]

;; [CLAUSE_6_BEGIN]
;; Breach Definition & Mandatory Remedies (Ab Initio Termination, Disgorgement, Class Action, Public Blacklist)
(assert (forall ((actor LegalEntity))
  (= (in_contract_breach actor)
     (or (exists ((conduct ConductCategory))
           (and (performed_conduct actor conduct) (deontic_prohibited actor conduct)))
         (exists ((artifact CoveredArtifact))
           (and (= (responsible_owner artifact) actor)
                (obligated_to_publish_openly artifact)
                (not (published_openly_without_research_restrictions artifact))))))))
(assert (forall ((actor LegalEntity))
  (= (subject_to_ab_initio_revocation_disgorgement_class_action_and_blacklist actor)
     (in_contract_breach actor))))
;; [CLAUSE_6_END]
