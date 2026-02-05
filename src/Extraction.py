# Convert stego to YCbCr and extract Y channel
stego = cv2.imread('stego_image.png')
stego_ycbcr = cv2.cvtColor(stego, cv2.COLOR_BGR2YCrCb)
Y_s = stego_ycbcr[:, :, 0]

# 1-Level LWT of Stego Y
LL_s, (LH_s, HL_s, HH_s) = pywt.wavedec2(Y_s, 'haar', level=1, mode='periodization')

# Hessenberg of LL_s
H_s, Q_s = hessenberg(LL_s, calc_q=True)

# SVD of H_s
U_s, S_s, Vt_s = svd(H_s)

# Extract singular values of watermark
S_w_extracted = (S_s[:k] - S[:k]) / alpha

# Reconstruct H_w
H_w_extracted = np.dot(U_w[:, :k], np.dot(np.diag(S_w_extracted), Vt_w[:k, :]))

# Reconstruct LL_wm
LL_wm_extracted = np.dot(Q_wm, np.dot(H_w_extracted, Q_wm.T))

# Reconstruct full LWT coefficients
coeffs_wm_extracted = [LL_wm_extracted, (LH_wm, HL_wm, HH_wm)]  # reuse detail bands
wm_recovered = pywt.waverec2(coeffs_wm_extracted, 'haar', mode='periodization')

# Decryption - inverse Arnold
def arnold_decrypt(img, iterations=3):
    N = img.shape[0]
    res = np.copy(img)
    for _ in range(iterations):
        temp = np.zeros_like(res)
        for x in range(N):
            for y in range(N):
                x_new = (2 * x - y) % N
                y_new = (-x + y) % N
                temp[x_new, y_new] = res[x, y]
        res = temp
    return res

wm_final = arnold_decrypt(wm_recovered)

show("Extracted Watermark", wm_final)
