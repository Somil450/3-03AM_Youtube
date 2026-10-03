import os
import subprocess
import json

PIPELINE_DIR = r"C:\Users\anand\.gemini\antigravity-ide\scratch\HORROR_AI_PIPELINE"
AUDIO_DIR = os.path.join(PIPELINE_DIR, "audio", "continuous")
VIDEO_DIR = os.path.join(PIPELINE_DIR, "video", "continuous")
OUT_FILE = r"C:\Users\anand\Downloads\303AM_MASTER_FINAL.mp4"

os.makedirs(AUDIO_DIR, exist_ok=True)
os.makedirs(VIDEO_DIR, exist_ok=True)

IMG = {
    "title":    r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\black_screen_303am_text_1791017531793.jpg",
    "hostel":   r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\hostel_room_bg_1791008254263.jpg",
    "corridor": r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\flickering_corridor_tubelight_1791018965730.jpg",
    "sleep":    r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\arjun_sleeping_phone_buzz_1791017379769.jpg",
    "phone":    r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\phone_screen_whatsapp_voice_1791017403568.jpg",
    "face":     r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\arjun_shocked_face_phone_1791017482267.jpg",
    "face_scared": r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\arjun_holding_phone_scared_1791030165441.jpg",
    "look_back": r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\arjun_looking_behind_1791030195059.jpg",
    "eyes_shut": r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\arjun_closing_eyes_1791030265937.jpg",
    "cough":    r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\arjun_coughing_shocked_1791018997112.jpg",
    "chair":    r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\empty_chair_camera_1791016562705.jpg",
    "door":     r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\door_with_knocking_1791019080276.jpg",
    "peep":     r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\creepy_peephole_1791016517714.jpg",
    "silhouette": r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\silhouette_in_corridor_1791030765063.jpg",
    "phone_play": r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\phone_playing_audio_1791030788668.jpg",
    "head":     r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\arjun_headphones_dark_1791019029021.jpg",
    "rec":      r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\phone_screen_future_recording_1791019145511.jpg",
    "hand":     r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\thumbnail_2_1791005371743.jpg",
    "thumb1":   r"C:\Users\anand\.gemini\antigravity-ide\brain\a8144a7d-d3ee-4178-a20f-33d7e7c5cad3\thumbnail_1_1791005349155.jpg",
}

# 1 continuous paragraph per scene for perfectly natural speaking.
# Punctuation (commas, periods) creates natural pauses.
scenes = [
    {
        "id": "scene_00_intro",
        "text": "रात के तीन बजकर तीन मिनट। पूरा कॉलेज हॉस्टल लगभग खाली और शांत था। कॉरिडोर में सिर्फ एक पीली ट्यूब लाइट जल रही थी, जो हर कुछ सेकंड में हल्की सी फ्लिकर कर रही थी। कमरे के अंदर अर्जुन गहरी नींद में था। सीलिंग फैन धीरे-धीरे घूम रहा था। खिड़की का पर्दा हवा से थोड़ा हिल रहा था।",
        "images": [
            (0.0, "title", 1),
            (3.5, "corridor", 2),
            (14.0, "hostel", 2),
            (17.5, "sleep", 3)
        ]
    },
    {
        "id": "scene_01_first_note",
        "text": "अचानक, फोन वाइब्रेट हुआ। फोन की स्क्रीन पर नोटिफिकेशन आया। व्हाट्सएप, अनजान नंबर, एक ऑडियो संदेश। अर्जुन ने आंखें खोलीं। उसने फोन उठाया, कुछ सेकंड तक स्क्रीन को देखता रहा, फिर ऑडियो प्ले कर दिया। कुछ नहीं। सिर्फ धीमी सांसों की आवाज़। फिर अचानक एक बहुत धीमी आवाज़ आई... अर्जुन। अर्जुन का चेहरा बदल गया। वह खुद से बोला, कौन है? कोई जवाब नहीं। उसने संदेश डिलीट कर दिया और वापस सो गया। उसे लगा कोई मज़ाक होगा।",
        "images": [
            (0.0, "sleep", 4),
            (3.0, "phone", 4),
            (9.0, "face", 5),
            (14.0, "phone_play", 6),
            (18.0, "face_scared", 6),
            (24.5, "hostel", 6),
            (27.0, "face_scared", 7),
            (30.0, "face", 5)
        ]
    },
    {
        "id": "scene_02_second_night",
        "text": "अगली रात। फिर वही समय। तीन बजकर तीन मिनट। इस बार अर्जुन की नींद अचानक फोन की वाइब्रेशन से खुलती है। वही अनजान नंबर। अर्जुन थोड़ा डरा हुआ था। उसने प्ले किया। पहले कुछ सेकंड सिर्फ सांसों की आवाज़। फिर एक आवाज़ आई... अर्जुन... अब तुम्हें... खांसी आएगी। अर्जुन कुछ समझ पाता उससे पहले, उसके मुंह से अचानक तेज़ खांसी निकली। अर्जुन जम गया। उसने धीरे-धीरे फोन की तरफ देखा। ऑडियो अभी भी चल रहा था। और दूसरी तरफ, उसकी ही खांसी की आवाज़ रिकॉर्डिंग में सुनाई दी। अर्जुन के चेहरे से रंग उड़ गया। उस रात वह सोया नहीं।",
        "images": [
            (0.0, "title", 4),
            (4.5, "sleep", 5),
            (9.0, "phone", 5),
            (13.5, "phone_play", 6),
            (16.5, "face_scared", 6),
            (23.0, "face", 7),
            (28.0, "cough", 9),
            (33.0, "face_scared", 9),
            (38.0, "phone_play", 9),
            (44.0, "eyes_shut", 8)
        ]
    },
    {
        "id": "scene_03_recording",
        "text": "तीसरी रात। अर्जुन ने फैसला किया कि वह सब रिकॉर्ड करेगा। उसने फोन को सामने रखा और कैमरा ऑन किया। अर्जुन कैमरे में बोलता है, अगर आज फिर मैसेज आया, तो मैं सब रिकॉर्ड करूंगा। घड़ी में तीन बजकर तीन मिनट हुए। फोन वाइब्रेट हुआ। अर्जुन ने प्ले किया। इस बार आवाज़ बहुत धीमी थी। तीन... दो... एक... और तभी, घिस्स्स, उसके पीछे रखी कुर्सी अपने आप थोड़ा पीछे खिसक गई। अर्जुन धीरे-धीरे पलटा। कुर्सी खाली थी। उसका कैमरा अभी भी रिकॉर्ड कर रहा था।",
        "images": [
            (0.0, "title", 5),
            (2.5, "chair", 5),
            (7.5, "face", 6),
            (14.0, "title", 6),
            (17.5, "phone", 7),
            (21.5, "phone_play", 8),
            (24.0, "face_scared", 8),
            (28.5, "chair", 9),
            (32.5, "look_back", 9),
            (37.5, "chair", 9)
        ]
    },
    {
        "id": "scene_04_knock",
        "text": "कुछ सेकंड तक कुछ नहीं हुआ। फिर, नॉक। अर्जुन ने दरवाज़े की तरफ देखा। कुछ नहीं। फिर, नॉक। इस बार थोड़ा तेज़। अर्जुन खड़ा हुआ। फिर तीसरी बार... नॉक, नॉक, नॉक। अर्जुन वहीं रुक गया। उसने रिकॉर्डिंग चेक की। रिकॉर्डिंग में भी तीन नॉक्स थे। लेकिन एक दिक्कत थी। रिकॉर्डिंग में नॉक्स कुछ सेकंड पहले रिकॉर्ड हो चुके थे, जबकि असली नॉक्स अभी हुए थे। अर्जुन की सांस रुकने लगी। वह धीरे-धीरे दरवाज़े के पास गया। और पीपहोल से बाहर देखा। कॉरिडोर खाली था। एक भी इंसान नहीं। फिर अचानक, बहुत दूर कॉरिडोर के अंत पर, एक काली परछाई दिखाई दी। अर्जुन पीछे हट गया। उसने दोबारा पीपहोल से देखा। परछाई गायब थी।",
        "images": [
            (0.0, "hostel", 6),
            (4.0, "door", 8),
            (6.5, "face_scared", 8),
            (9.0, "door", 8),
            (12.5, "hostel", 8),
            (15.0, "door", 9),
            (19.0, "chair", 9),
            (23.5, "face_scared", 10),
            (29.0, "door", 9),
            (33.5, "peep", 9),
            (38.0, "silhouette", 10),
            (43.5, "eyes_shut", 9),
            (47.0, "peep", 9)
        ]
    },
    {
        "id": "scene_05_inside",
        "text": "अर्जुन वापस कमरे में आया। उसने फोन उठाया। रिकॉर्डिंग अभी भी चल रही थी। उसने हेडफोन्स लगाए। पहले सिर्फ उसकी खुद की सांसें सुनाई दीं। फिर एक आवाज़, बहुत धीमी। पीपहोल से मत देखना। अर्जुन फ्रीज़ हो गया। आवाज़ आगे बोली। वह बाहर नहीं है। वह अंदर है। अर्जुन ने धीरे से हेडफोन्स निकाल दिए। उसने पूरे कमरे को देखा। बिस्तर, कुर्सी, खिड़की, बाथरूम का दरवाज़ा। कुछ भी नहीं। फिर सीलिंग फैन की आवाज़ अचानक बंद हो गई। कमरा बिल्कुल शांत।",
        "images": [
            (0.0, "hostel", 8),
            (3.5, "head", 8),
            (7.5, "head", 9),
            (11.5, "head", 10),
            (15.0, "face_scared", 10),
            (17.5, "head", 10),
            (21.0, "look_back", 10),
            (24.5, "hostel", 9),
            (32.0, "hostel", 9)
        ]
    },
    {
        "id": "scene_06_kabir",
        "text": "अचानक फोन बजा। कबीर कॉलिंग। अर्जुन ने तुरंत कॉल उठाया और बोला, कबीर? दूसरी तरफ कुछ सेकंड तक सिर्फ सांसें। फिर कबीर की आवाज़। अर्जुन, सोना मत। अर्जुन ने पूछा, क्यों? कबीर बोला, बस सोना मत। अर्जुन थोड़ा गुस्से में पूछता है, तू है कहां? कुछ सेकंड शांति रही। फिर कबीर बोला, मैं तेरे कमरे में ही हूं। अर्जुन का चेहरा सफेद पड़ जाता है। वह धीरे-धीरे कमरे के चारों तरफ देखता है और कहता है, बकवास मत कर। कबीर बोला, मैं मज़ाक नहीं कर रहा। अर्जुन बोला, तो सामने आ। कबीर बहुत धीमी आवाज़ में बोलता है, अर्जुन, मैं तेरे सामने खड़ा हूं। कॉल कट। अर्जुन के हाथ कांपने लगते हैं। लेकिन कमरे में कोई नहीं था।",
        "images": [
            (0.0, "face", 8),
            (4.5, "face", 8),
            (8.5, "hostel", 9),
            (11.5, "face_scared", 9),
            (15.5, "face_scared", 9),
            (19.5, "face", 9),
            (22.5, "hostel", 10),
            (27.0, "look_back", 10),
            (31.5, "hostel", 10),
            (36.0, "face_scared", 10),
            (40.5, "hostel", 10),
            (43.5, "eyes_shut", 10)
        ]
    },
    {
        "id": "scene_07_paradox",
        "text": "फोन की स्क्रीन अचानक ऑन हुई। एक मैसेज आया। टाइमस्टैम्प था, तीन बजकर दो मिनट इकतालीस सेकंड। अर्जुन ने घड़ी देखी। तीन बजकर तीन मिनट। मैसेज मिलने का समय पहले का था। अर्जुन कन्फ्यूज़्ड था। उसने मैसेज खोला। उसमें सिर्फ एक लाइन थी। अब तुम यह पढ़ रहे हो। फिर दूसरा मैसेज आया। अब तुम पीछे देखोगे। अर्जुन ने पीछे देखने की कोशिश की, लेकिन खुद को रोक लिया।",
        "images": [
            (0.0, "phone", 9),
            (5.5, "phone", 9),
            (11.5, "face", 9),
            (15.5, "phone", 10),
            (18.5, "phone", 10),
            (21.0, "face_scared", 10),
            (23.5, "look_back", 10)
        ]
    },
    {
        "id": "scene_08_future",
        "text": "अर्जुन ने फोन में रिकॉर्डिंग्स खोलीं। एक नई ऑडियो फाइल दिखाई दी। नाम था, छह बजकर तेरह मिनट। अर्जुन चौंक गया। अभी सिर्फ तीन बजकर तीन मिनट था। उसने रिकॉर्डिंग प्ले की। उसमें उसकी अपनी आवाज़ थी। मुझे समझ नहीं आ रहा। अर्जुन ने तुरंत फोन बंद कर दिया। फिर रिकॉर्डिंग अपने आप आगे चलने लगी। उसकी आवाज़ आई, अगर कोई यह रिकॉर्डिंग सुन रहा है। अर्जुन फुसफुसाया, यह मेरी आवाज़ है। रिकॉर्डिंग में उसकी आवाज़ ने उसी समय कहा, यह मेरी आवाज़ है। अर्जुन जम गया। फिर रिकॉर्डिंग में उसकी आवाज़ बोली, अब मैं बोलूंगा, कि मेरे पीछे कोई खड़ा है। अर्जुन की आंखें धीरे-धीरे फैल गईं। उसने पीछे नहीं देखा।",
        "images": [
            (0.0, "rec", 10),
            (5.5, "rec", 10),
            (8.0, "face", 10),
            (13.5, "face_scared", 10),
            (17.0, "face_scared", 10),
            (21.0, "face", 10),
            (25.0, "face_scared", 10),
            (28.5, "face_scared", 10),
            (33.0, "eyes_shut", 10),
            (37.5, "look_back", 10),
            (42.0, "look_back", 10)
        ]
    },
    {
        "id": "scene_09_camera",
        "text": "अर्जुन ने फोन टेबल पर रख दिया। कुछ सेकंड तक कुछ नहीं हुआ। फिर फोन स्क्रीन ऑन हुई। कैमरा एक्टिवेट हो गया। कैमरा खुद रिकॉर्डिंग कर रहा था। अर्जुन ने फोन उठाया। स्क्रीन पर लाइव कैमरा में अर्जुन दिखाई दे रहा था। लेकिन फ्रेम के पीछे, कमरे का एक हिस्सा दिखाई दे रहा था जो अर्जुन को दिखाई नहीं दे रहा था। स्क्रीन पर लिखा आया, रिकॉर्डिंग। फिर अचानक, सेंडिंग। वीडियो अपने आप भेजा गया। किसे? यू। अर्जुन ने कॉन्टैक्ट को देखा। वह कॉन्टैक्ट उसके फोन में पहले कभी नहीं था।",
        "images": [
            (0.0, "chair", 9),
            (3.5, "thumb1", 10),
            (9.0, "thumb1", 10),
            (16.0, "phone", 10),
            (20.5, "phone", 10),
            (25.0, "face_scared", 10)
        ]
    },
    {
        "id": "scene_10_finale",
        "text": "फिर एक आखिरी व्हाट्सएप संदेश आया। अनजान नंबर। सात सेकंड का। अर्जुन की उंगली प्ले बटन के ऊपर रुक गई। वह कुछ सेकंड तक सोचता रहा। फिर उसने प्ले किया। पहले सिर्फ सांस। फिर आवाज़। अगर तुम यह सुन रहे हो... तो पीछे मत देखना। अर्जुन की आंखें फैल गईं। कमरे में सन्नाटा। फिर, नॉक। अर्जुन की आंखें दरवाज़े की तरफ जाती हैं, लेकिन वह नहीं हिलता। फिर, नॉक। इस बार आवाज़ उसके बिल्कुल पीछे से आती है। अर्जुन की सांस रुक जाती है। तीसरी बार, नॉक। लेकिन इस बार आवाज़ इतनी करीब थी जैसे कोई उसके कान के बिल्कुल पीछे खड़ा हो। अर्जुन की आंखों में डर। उसकी गर्दन धीरे-धीरे पीछे मुड़ने लगती है।",
        "images": [
            (0.0, "phone", 10),
            (5.0, "face", 10),
            (8.5, "phone_play", 10),
            (11.5, "hostel", 10),
            (14.5, "face_scared", 10),
            (17.0, "face_scared", 10),
            (21.5, "face_scared", 10),
            (25.0, "door", 10),
            (28.0, "look_back", 10),
            (31.5, "look_back", 10),
            (36.0, "eyes_shut", 10),
            (38.5, "hand", 10),
            (42.5, "hand", 10),
            (46.0, "look_back", 10)
        ]
    },
    {
        "id": "scene_11_outro",
        "text": "तीन बजकर तीन मिनट।",
        "images": [
            (0.0, "title", 10)
        ]
    }
]

def get_audio_duration(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
    )
    try:
        return float(r.stdout.strip())
    except:
        return 5.0

def make_complex_filter(images_timeline, total_duration):
    # images_timeline: [(start_time, img_key, horror_level)]
    # We will pad the last image to the total_duration
    filter_strs = []
    
    # Process each image with its horror VFX independently
    for i, (t, key, hlvl) in enumerate(images_timeline):
        noise = 2 + hlvl * 2.5
        flicker = 0.5 + hlvl * 1.5
        vig = 0.1 + hlvl * 0.08
        
        # Calculate duration of this image
        if i < len(images_timeline) - 1:
            dur = images_timeline[i+1][0] - t
        else:
            dur = total_duration - t
            if dur <= 0: dur = 1.0 # fallback
            
        vf = (
            f"[{i}:v]scale=1920:1080:force_original_aspect_ratio=decrease,"
            f"pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=black,"
            f"setsar=1,"
            f"noise=alls={noise}:allf=t+u,"
            f"vignette={vig},"
            f"eq=brightness='-0.025*sin(t*{flicker:.2f})',"
            f"trim=duration={dur},"
            f"setpts=PTS-STARTPTS[v{i}];"
        )
        filter_strs.append(vf)
        
    # Concat them
    concat_inputs = "".join([f"[v{i}]" for i in range(len(images_timeline))])
    concat_filter = f"{concat_inputs}concat=n={len(images_timeline)}:v=1:a=0[vout]"
    filter_strs.append(concat_filter)
    
    return "".join(filter_strs)

print("=== 3:03 AM - MASTER CONTINUOUS HORROR EPISODE ===")
scene_videos = []

for idx, scene in enumerate(scenes):
    sid = scene["id"]
    text = scene["text"]
    timeline = scene["images"]
    
    audio_path = os.path.join(AUDIO_DIR, f"{sid}.wav")
    video_path = os.path.join(VIDEO_DIR, f"{sid}.mp4")
    
    if not os.path.exists(audio_path):
        print(f"[{idx+1}/{len(scenes)}] Generating natural audio for: {sid}")
        temp_audio = audio_path + ".temp.wav"
        subprocess.run(
            ["python", "-m", "edge_tts",
             "--voice", "hi-IN-MadhurNeural",
             "--text", text,
             "--write-media", temp_audio],
            check=True
        )
        
        # Pad with exactly 0.5s silence at the start and end to prevent word clipping during concat
        subprocess.run([
            "ffmpeg", "-y", "-i", temp_audio,
            "-af", "apad=pad_dur=0.5,adelay=500|500",
            audio_path
        ], check=True)
        os.remove(temp_audio)
        
    dur = get_audio_duration(audio_path)
    
    print(f"[{idx+1}/{len(scenes)}] Rendering continuous scene: {sid} ({dur:.1f}s)")
    
    # Build FFmpeg command with multiple inputs
    cmd = ["ffmpeg", "-y"]
    for _, key, _ in timeline:
        cmd.extend(["-loop", "1", "-i", IMG[key]])
        
    cmd.extend(["-i", audio_path])
    
    filter_graph = make_complex_filter(timeline, dur)
    
    cmd.extend([
        "-filter_complex", filter_graph,
        "-map", "[vout]", "-map", f"{len(timeline)}:a",
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest",
        video_path
    ])
    subprocess.run(cmd, check=True)
        
    scene_videos.append(video_path)

print("\nConcatenating all master scenes...")
list_file = os.path.join(VIDEO_DIR, "concat_list.txt")
with open(list_file, "w", encoding="utf-8") as f:
    for vid in scene_videos:
        f.write("file '{}'\n".format(vid.replace("\\", "/")))

subprocess.run([
    "ffmpeg", "-y",
    "-f", "concat", "-safe", "0", "-i", list_file,
    "-c", "copy", OUT_FILE
], check=True)

print(f"\nDONE! Flawless master episode saved to:\n{OUT_FILE}")
