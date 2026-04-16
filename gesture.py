import cv2
import mediapipe as mp

# Initialize Mediapipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

def get_gesture(hand_landmarks):
    lms = hand_landmarks.landmark
    
    # Check if the 4 fingers are extended (tip vertically above PIP joint)
    fingers_extended = [
        lms[8].y < lms[6].y,   # Index
        lms[12].y < lms[10].y, # Middle
        lms[16].y < lms[14].y, # Ring
        lms[20].y < lms[18].y  # Pinky
    ]
    
    fingers_all_extended = all(fingers_extended)
    fingers_folded = not any(fingers_extended)
    
    # Thumb logic:
    # A true 'Thumbs Up' has the thumb tip pointing UP. 
    # It should be higher than the Index Finger Knuckle (MCP = 5) and the Thumb IP joint (3).
    thumb_is_up = lms[4].y < lms[5].y and lms[4].y < lms[3].y
    
    # 1. Open Palm: All 4 fingers up
    if fingers_all_extended:
        return "I need water."
    
    # 2. Thumbs Up: 4 fingers folded, thumb pointing strongly up
    if fingers_folded and thumb_is_up:
        return "I am okay."
    
    # 3. Closed Fist: 4 fingers folded, and thumb isn't sticking up
    if fingers_folded and not thumb_is_up:
        return "Emergency/Pain!"
        
    return "Scanning..."

cap = cv2.VideoCapture(0)

print("Starting Gesture Recognition... Press 'q' to quit.")

while cap.isOpened():
    success, img = cap.read()
    if not success:
        break

    # Flip and convert to RGB
    img = cv2.flip(img, 1)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    status_text = "No hand detected"

    if results.multi_hand_landmarks:
        for hand_lms in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, hand_lms, mp_hands.HAND_CONNECTIONS)
            status_text = get_gesture(hand_lms)
            
            # --- IoT Integration Tip ---
            # This is where you would send a signal to your ESP32
            # Example: requests.get(f"http://{esp32_ip}/alert?msg={status_text}")
            # ---------------------------

    # Display results
    cv2.rectangle(img, (0, 0), (400, 60), (255, 255, 255), -1)
    cv2.putText(img, status_text, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    
    cv2.imshow("Hospital Gesture Call System", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()