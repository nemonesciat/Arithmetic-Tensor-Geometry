import ATG.Blocks
namespace ATG

set_option maxRecDepth 4096
set_option maxHeartbeats 1000000

theorem original_fifty : Exact (power T 50) (power Q 50) 31451 := by
  unfold T Q
  rw [← repeat_diagonal, ← repeat_diagonal]
  exact certificate _ _ 31451 15 (by decide +kernel) (by decide +kernel)

theorem assisted_fifty : Exact (tensor (power T 50) T) (tensor (power Q 50) T) 21925 := by
  unfold T Q
  rw [← repeat_diagonal, ← repeat_diagonal]
  exact certificate (1 :: List.replicate 50 1) (1 :: List.replicate 50 2) 21925 15
    (by decide +kernel) (by decide +kernel)

theorem fifty_schedule : blocks 50 6 = 18048 := by
  apply blocks_eq
  unfold task
  exact certificate _ _ 18048 17 (by decide +kernel) (by decide +kernel)

theorem ten_schedule : blocks 10 4 = 9 := by
  apply blocks_eq
  unfold task
  exact certificate _ _ 9 5 (by decide +kernel) (by decide +kernel)

end ATG
