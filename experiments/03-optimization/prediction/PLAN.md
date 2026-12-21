# Prospective check of schedule ranking

This protocol was written following the Iris and Wine pilot and before evaluating the two datasets below. No claims of formal preregistration. Retain negative results.

## Task and outcomes

Use UCI Seeds and Banknote Authentication. Use 40 reproducible balanced splits each with 120 training rows and all remaining rows held out. Fit one-hot ridge regression with the pilot's feature normalization and penalty 0.1 including the intercept. Start at zero. Use ten passes, constant learning rates 0.05 and 0.2, single-row updates. Independently test training rows ordered by first feature and randomly relabeled. Evaluate 16 coprime positive strides below 60 modulo 120 and their exact reversals, with one common random starting index for the forward walks. Repeat each fixed order each epoch. Compare to fresh random reshuffling and a fixed random order.

Primary predictor is the one-insertion score. Primary outcome is median within-split ratio of training objective gap to fresh reshuffling, reported separately by dataset, rate and layout. Also report rank, exact hits, top quartile hits, winner of reversal pairs, Spearman correlation and mean held-out loss. Quantify regret against the best of these 32 in hindsight. The candidate set excludes the controls. No test outcomes or optimum in selection. Only the evaluation code solves the regression. Report results even if none improves. Splits overlap.

## Predictors

Write each update as w ← w + η(bᵢ − Hᵢw). Compute h as the mean Hessian trace per dimension. Freeze the scalar proxy w₀ = mean(b)/h, distinct from the training initial state. Let fᵢ be bᵢ − Hᵢw₀ centered over the training rows. Score the predicted one-pass displacement in the mean Hessian energy. Starting all channels at zero and writing r = 1 − ηh, accumulate

- v₀ ← r v₀ + η fᵢ
- v₁ ← r v₁ − η (Hᵢ − hI) v₀
- v₂ ← r v₂ − η (Hᵢ − hI) v₁

All right sides use old values. Compare the scalar filter v₀, the primary v₀ + v₁, and v₀ + v₁ + v₂. The scalar filter weights the cyclic signal by a geometric kernel. Its discrete Fourier response is the one in the pilot. The first insertion retains an ordered curvature interaction and the next adds a third-order interaction. These are approximations for the real objective. Also test maximum centered prefix norm and the unweighted second-order score from summing Hᵢ times earlier centered forces. Include stride 73 via its reverse-47 family.

## Costs and finite precision

Report row scans and state sizes. Repeat evaluation with each updated parameter rounded to the nearest multiple of 1/256 (ties toward positive infinity), keeping predictions unchanged. This isolates one kind of quantization. No speedup claim. The primary question concerns full precision. Assess whether the first insertion improves on the scalar filter and how ranking changes under rounding.
