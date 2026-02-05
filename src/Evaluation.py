def calculate_ncc(original_wm, extracted_wm):

    # Flatten arrays if needed
    orig = original_wm.flatten().astype(np.float64)
    extr = extracted_wm.flatten().astype(np.float64)

    # Mean-center the signals
    orig_mean = np.mean(orig)
    extr_mean = np.mean(extr)
    orig_centered = orig - orig_mean
    extr_centered = extr - extr_mean

    # Calculate numerator and denominators
    numerator = np.sum(orig_centered * extr_centered)
    denom_orig = np.sqrt(np.sum(orig_centered ** 2))
    denom_extr = np.sqrt(np.sum(extr_centered ** 2))

    # Handle division by zero
    if denom_orig == 0 or denom_extr == 0:
        return 0.0

    ncc = numerator / (denom_orig * denom_extr)
    return ncc


psnr_val = psnr(cover, stego_bgr)
print(f"PSNR: {psnr_val:.2f} dB")

ssim_val = ssim(cover, stego_bgr, channel_axis=-1)
print(f"SSIM: {ssim_val:.4f}")

ncc_score = calculate_ncc(watermark, wm_final)
print(f"NCC: {ncc_score:.4f}")
