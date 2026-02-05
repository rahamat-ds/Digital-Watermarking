#embedding in S
alpha = 0.015
k = 200

S_embedded = S[:k] + alpha * S_w[:k]
H_LL_emb = np.dot(U[:, :k], np.dot(np.diag(S_embedded), Vt[:k, :]))
LL_embedded = np.dot(Q, np.dot(H_LL_emb, Q.T))

#RECONSTRUCTION of STEGO
#inverse LWT
coeffs_embedded = [LL_embedded, (LH, HL, HH)]
Y_embedded = pywt.waverec2(coeffs_embedded, 'haar', mode='periodization')


# Clip values to valid range and convert to uint8
Y_embedded = np.clip(Y_embedded, 0, 255).astype(np.uint8)
# Y_embedded = np.clip(np.round(Y_embedded), 0, 255).astype(np.uint8)

# Merging and converting into BGR
stego_ycbcr = cv2.merge((Y_embedded, Cr, Cb))
stego_bgr = cv2.cvtColor(stego_ycbcr, cv2.COLOR_YCrCb2BGR)

#save and display
cv2.imwrite('stego_image.png', stego_bgr)
show("Stego Image", stego_bgr)
