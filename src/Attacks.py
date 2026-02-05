#JPEG_ATTACK
cv2.imwrite('jpeg_attack.jpg', stego_bgr, [int(cv2.IMWRITE_JPEG_QUALITY), 80])
jpeg_attacked = cv2.imread('jpeg_attack.jpg')
show("JPEG Attacked (50)", jpeg_attacked)

psnr_val = psnr(cover, jpeg_attacked)
print(f"PSNR: {psnr_val:.2f} dB")

ssim_val = ssim(cover, jpeg_attacked, channel_axis=-1)
print(f"SSIM: {ssim_val:.4f}")


#JPEG2000_ATTACK
def jpeg2000_attack(input_img, output_path='jpeg2000_compressed.jp2'):
    cv2.imwrite(output_path, input_img, [cv2.IMWRITE_JPEG2000_COMPRESSION_X1000, 500])
    attacked_img = cv2.imread(output_path)
    return attacked_img

jpeg2000_img = jpeg2000_attack(stego_bgr) 
show("JPEG2000 Compressed", jpeg2000_img)

psnr_val = psnr(cover, jpeg2000_img)
print(f"PSNR: {psnr_val:.2f} dB")
ssim_val = ssim(cover, jpeg2000_img, channel_axis=-1)
print(f"SSIM: {ssim_val:.4f}")


#GAUSSIAN-NOISE_ATTACK
def add_gaussian_noise(image, mean=0, sigma=0.1):
    noisy = image + np.random.normal(mean, sigma, image.shape)
    noisy = np.clip(noisy, 0, 255).astype(np.uint8)
    return noisy

gaussian_attacked = add_gaussian_noise(stego_bgr)
cv2.imwrite('gaussian_attack (0.1).png', gaussian_attacked)
show("Gaussian Noise Attack (0.1)", gaussian_attacked)


#SALT-AND-PEPPER_ATTACK
def salt_pepper_noise(image, prob=0.001):
    output = np.copy(image)
    black = 0
    white = 255
    probs = np.random.rand(*image.shape[:2])
    output[probs < prob] = black
    output[probs > 1 - prob] = white
    return output

sp_attacked = salt_pepper_noise(stego_bgr)
cv2.imwrite('sp_attack.png', sp_attacked)
show("Salt & Pepper Noise Attack", sp_attacked)


#POISSON-NOISE_ATTACK
def add_poisson_noise(img):
    noisy = np.random.poisson(img.astype(np.uint16)).clip(0, 255).astype(np.uint8)
    return noisy

poisson_noisy_img = add_poisson_noise(stego_bgr)
cv2.imwrite('poisson_attack.png', poisson_noisy_img)
show("Poisson Noise", poisson_noisy_img)


#SPECKLE-NOISE_ATTACK
def add_speckle_noise(img):
    noise = np.random.randn(*img.shape) * 0.01
    noisy_img = img + img * noise
    return np.clip(noisy_img, 0, 255).astype(np.uint8)


speckle_img = add_speckle_noise(stego_bgr)
show("Speckle Noise", speckle_img)
cv2.imwrite('speckle_attack.png', speckle_img)


#SHARPENING_ATTACK
def sharpening_attack(img):
    kernel = np.array([[0, -1, 0],
                       [-1, 5,-1],
                       [0, -1, 0]])
    sharp_img = cv2.filter2D(img, -1, kernel)
    return sharp_img

sharpened_img = sharpening_attack(stego_bgr)
show("Sharpened Image", sharpened_img)
cv2.imwrite('sharpening_attack.png', sharpened_img)


#DARKENING_ATTACK
def darken_image(img, beta=-20):  # -50 makes image darker
    dark_img = cv2.convertScaleAbs(img, alpha=1, beta=beta)
    return dark_img

dark_img = darken_image(stego_bgr)
show("Darkened Image", dark_img)
cv2.imwrite('darkening_attack.png', dark_img)


#HISTOGRAM-EQUALIZATION
def histogram_equalization_y(img):
    ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
    y, cr, cb = cv2.split(ycrcb)
    y_eq = cv2.equalizeHist(y)
    equalized = cv2.merge((y_eq, cr, cb))
    return cv2.cvtColor(equalized, cv2.COLOR_YCrCb2BGR)

eq_img = histogram_equalization_y(stego_bgr)
show("Histogram Equalized", eq_img)


#ROTATION-ATTACK
def rotate_image(image, angle):
    h, w = image.shape[:2]
    center = (w // 2, h // 2)
    M = cv2.getRotationMatrix2D(center, angle, 1.0)
    rotated = cv2.warpAffine(image, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return rotated

rotated_attack = rotate_image(stego_bgr, angle=90)


#SCALED_ATTACK
def scale_image(image, scale_factor):
    h, w = image.shape[:2]
    resized = cv2.resize(image, (0, 0), fx=scale_factor, fy=scale_factor, interpolation=cv2.INTER_LINEAR)

    if scale_factor < 1.0:
        # Pad to original size
        pad_h = (h - resized.shape[0]) // 2
        pad_w = (w - resized.shape[1]) // 2
        scaled = cv2.copyMakeBorder(resized, pad_h, h - resized.shape[0] - pad_h,
                                               pad_w, w - resized.shape[1] - pad_w,
                                               cv2.BORDER_REPLICATE)
    else:
        # Crop center to original size
        start_x = (resized.shape[1] - w) // 2
        start_y = (resized.shape[0] - h) // 2
        scaled = resized[start_y:start_y+h, start_x:start_x+w]

    return scaled

scaled_attack = scale_image(stego_bgr, scale_factor=1.025)


#TRANSLATION_ATTACK
def translate_image(image, tx, ty):
    M = np.float32([[1, 0, tx], [0, 1, ty]])
    h, w = image.shape[:2]
    translated = cv2.warpAffine(image, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
    return translated

translated_attack = translate_image(stego_bgr, tx=0, ty=10)


#FLIPPING_ATTACK
def flip_image(image, mode='horizontal'):

    if mode == 'horizontal':
        flipped = cv2.flip(image, 1)  # flip around y-axis
    elif mode == 'vertical':
        flipped = cv2.flip(image, 0)  # flip around x-axis
    else:
        raise ValueError("Mode must be 'horizontal' or 'vertical'")

    return flipped

horizontal_flipped = flip_image(stego_bgr, mode='horizontal')


#GAUSSIAN-BLUR_ATTACK
blurred = cv2.GaussianBlur(stego_bgr, (3, 3), sigmaX=0.3)
cv2.imwrite("attacked_gaussian_blur.png", blurred)

show("Gaussian Blur Attacked", blurred)

psnr_val = psnr(cover, blurred)
print(f"PSNR: {psnr_val:.2f} dB")
ssim_val = ssim(cover, eq_img, channel_axis=-1)
print(f"SSIM: {ssim_val:.4f}")