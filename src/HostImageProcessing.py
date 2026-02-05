#YCbCr conversion
cover_ycbcr = cv2.cvtColor(cover, cv2.COLOR_BGR2YCrCb)
Y, Cr, Cb = cv2.split(cover_ycbcr)

show("Cover Image (Y)", Y)

def lwt_decompose(img):
    coeffs = pywt.wavedec2(img, 'haar', level=1, mode='periodization')
    LL, (LH, HL, HH) = coeffs
    return LL, (LH, HL, HH)

#LWT Decomposition
coeffs = pywt.wavedec2(Y, 'haar', level=1, mode='periodization')
LL, (LH, HL, HH) = coeffs

show("LL sub-band", LL)

# Hessenberg Decomposition on LL1
H_LL, Q = hessenberg(LL, calc_q=True)
show("Hessenberg Matrix", H_LL)

#SVD
U, S, Vt = svd(H_LL)