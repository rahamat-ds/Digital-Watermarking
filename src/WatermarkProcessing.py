def arnold_encrypt(img, iterations=3):
    N = img.shape[0]
    res = np.copy(img)
    for _ in range(iterations):
        temp = np.zeros_like(res)
        for x in range(N):
            for y in range(N):
                x_new = (x + y) % N
                y_new = (x + 2 * y) % N
                temp[x_new, y_new] = res[x, y]
        res = temp
    return res

e_wm = arnold_encrypt(watermark)
show("Encrypted Watermark", e_wm)

coeffs_e_wm1 = pywt.wavedec2(e_wm, 'haar', level=1)
LL_wm, (LH_wm, HL_wm, HH_wm) = coeffs_e_wm1

H_wm, Q_wm = hessenberg(LL_wm, calc_q=True) #Hessenberg_decomposition

U_w, S_w, Vt_w = svd(H_wm) #Singular_Value_Decomposition

show("LL_wm", LL_wm)
show("H_wm", H_wm)

