# Machine Learning and Model Architecture

## Use a hybrid system

Use deterministic rules for accounting invariants and calculations. Use ML for pattern recognition, classification, matching, extraction, and anomaly prioritization. Use LLMs for language understanding, explanations, and orchestrating permitted tools.

## Model/task mapping

| Task | Candidate approach |
|---|---|
| OCR | PaddleOCR, RapidOCR, Tesseract (benchmark on target docs) |
| Layout understanding | LayoutLMv3, Donut, other evaluated document models |
| Document classification | Fine-tuned transformer or classical classifier |
| Expense classification | Rules + gradient boosting / linear model / transformer |
| Vendor matching | Normalization + fuzzy matching + embeddings |
| Transaction matching | Deterministic candidate generation + scoring |
| Duplicate detection | File hash + exact keys + fuzzy similarity |
| Anomaly detection | Robust statistics, Isolation Forest, One-Class methods |
| Clustering | K-means / hierarchical / density-based methods as appropriate |
| Forecasting | Baselines first, then time-series models with backtesting |
| Semantic retrieval | Sentence Transformers embeddings + vector index |
| Language/agent reasoning | LLM with constrained tools and structured outputs |

## Training data requirements

A labeled example should include:
- Organization consent and permitted use.
- Source document or transaction reference.
- Ground-truth label.
- Reviewer identity and approval timestamp.
- Accounting policy version.
- Jurisdiction.
- Model input version.
- Data split assignment.
- Sensitive-data handling status.

Do not use unreviewed AI predictions as ground truth. Do not mix tenants' private data in shared training without explicit authorization and privacy controls.

## Evaluation

OCR:
- Character error rate.
- Word error rate.
- Field exact-match accuracy.
- Amount/date/vendor accuracy.
- Performance by document type, language, image quality, and vendor.

Classification:
- Precision, recall, F1 per class.
- Confusion matrix.
- Calibration.
- Abstention rate.
- Performance on unseen vendors and periods.

Anomaly detection:
- Precision at review capacity.
- False-positive rate.
- Detection rate on known seeded anomalies.
- Explainability and reviewer usefulness.

Forecasting:
- Backtesting by time.
- MAE / RMSE / MAPE where appropriate.
- Baseline comparison.
- Prediction interval coverage.

## Confidence and abstention

Confidence thresholds must be calibrated against validation data. Example initial workflow only:
- High confidence: may enter a draft-ready queue if all hard validations pass.
- Medium confidence: reviewer confirmation.
- Low confidence: request clarification or evidence.
- Any failed hard control: block posting regardless of confidence.

Never treat 95% model confidence as a universal guarantee.

## Feedback learning

Store:
- Original prediction.
- Final reviewed value.
- Correction reason.
- Reviewer.
- Timestamp.
- Policy version.
- Model version.
- Training eligibility.
- Tenant consent and data-use scope.

Use periodic, versioned retraining with holdout tests, drift monitoring, rollback, and approval. Do not silently modify a production model based on a single correction.

## Data drift

Monitor:
- New vendors.
- New document layouts.
- Currency and locale changes.
- New transaction descriptions.
- Accounting policy changes.
- New tax rules.
- Shifts in expense patterns.
- OCR degradation by device or image type.

A drift alert should trigger evaluation and possibly manual review, not automatic retraining.
