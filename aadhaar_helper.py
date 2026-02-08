import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox

# ===== TRANSLATIONS =====
TRANSLATIONS = {
    'English': {
        'title': 'Aadhaar Helper',
        'subtitle': 'Find the best time to update your Aadhaar',
        'language': 'Language',
        'location': 'Your Location',
        'select_state': 'Select State',
        'select_district': 'Select District',
        'update_type': 'What do you want to update?',
        'address': 'Address',
        'name': 'Name',
        'mobile': 'Mobile Number',
        'photo': 'Photo',
        'fingerprint': 'Fingerprint',
        'check_date': 'Check Specific Date',
        'select_month': 'Select Month',
        'select_day': 'Select Day',
        'check': 'Check',
        'best_time': 'Best Time to Visit',
        'worst_time': 'Avoid These Months',
        'life_events': 'Life Event Guidance',
        'waiting_time': 'Expected Wait Time',
        'seasonal_map': 'Seasonal Pattern',
        'your_area': 'In Your Area',
        'easy': 'Easy',
        'moderate': 'Moderate',
        'busy': 'Busy',
        'very_busy': 'Very Busy',
        'minutes': 'minutes',
        'low_crowd': 'Low crowd, walk right in!',
        'medium_crowd': 'Some waiting, not too long',
        'high_crowd': 'Long queues expected',
        'very_high_crowd': 'Very crowded! Come another day',
        'marriage_advice': 'Just married? Update your name now',
        'education_advice': 'Moving for studies? Update address first',
        'job_advice': 'New job? Update mobile number',
        'dependency_high': 'Most people visit in these months',
        'dependency_low': 'Visits spread throughout year',
        'month_guide': 'Month-wise Guide',
        'crowd_legend': 'Crowd Legend',
        'legend_low': 'Low – Walk in easily',
        'legend_medium': 'Medium – Some waiting',
        'legend_high': 'High – Long queues',
        'legend_very_high': 'Very High – Avoid today',
        'quick_tips': 'Quick Tips',
        'tip_1': 'Visit before 11 AM',
        'tip_2': 'Carry original documents',
        'tip_3': 'Avoid weekends & holidays',
        'tip_4': 'Biometrics take longer time',
        'months': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
        'states': {
            'Andhra Pradesh': 'Andhra Pradesh',
            'Arunachal Pradesh': 'Arunachal Pradesh',
            'Assam': 'Assam',
            'Bihar': 'Bihar',
            'Chhattisgarh': 'Chhattisgarh',
            'Goa': 'Goa',
            'Gujarat': 'Gujarat',
            'Haryana': 'Haryana',
            'Himachal Pradesh': 'Himachal Pradesh',
            'Jharkhand': 'Jharkhand',
            'Karnataka': 'Karnataka',
            'Kerala': 'Kerala',
            'Madhya Pradesh': 'Madhya Pradesh',
            'Maharashtra': 'Maharashtra',
            'Manipur': 'Manipur',
            'Meghalaya': 'Meghalaya',
            'Mizoram': 'Mizoram',
            'Nagaland': 'Nagaland',
            'Odisha': 'Odisha',
            'Punjab': 'Punjab',
            'Rajasthan': 'Rajasthan',
            'Sikkim': 'Sikkim',
            'Tamil Nadu': 'Tamil Nadu',
            'Telangana': 'Telangana',
            'Tripura': 'Tripura',
            'Uttar Pradesh': 'Uttar Pradesh',
            'Uttarakhand': 'Uttarakhand',
            'West Bengal': 'West Bengal',
        },
        'documents': {
            'Electricity Bill': 'Electricity Bill',
            'Water Bill': 'Water Bill',
            'Rent Agreement': 'Rent Agreement',
            'Bank Passbook': 'Bank Passbook',
            'Marriage Certificate': 'Marriage Certificate',
            'Gazette Notification': 'Gazette Notification',
            'Birth Certificate': 'Birth Certificate',
            'Mobile Number (OTP verification)': 'Mobile Number (OTP verification)',
            'No documents required (Biometric centre visit)': 'No documents required (Biometric centre visit)',
        },
        'documents_required': 'Documents Required',
    },
    'हिंदी': {
        'title': 'आधार सहायक',
        'subtitle': 'अपना आधार अपडेट करने का सही समय जानें',
        'language': 'भाषा',
        'location': 'आपका स्थान',
        'select_state': 'राज्य चुनें',
        'select_district': 'जिला चुनें',
        'update_type': 'आप क्या अपडेट करना चाहते हैं?',
        'address': 'पता',
        'name': 'नाम',
        'mobile': 'मोबाइल नंबर',
        'photo': 'फोटो',
        'fingerprint': 'फिंगरप्रिंट',
        'check_date': 'विशिष्ट तिथि जांचें',
        'select_month': 'महीना चुनें',
        'select_day': 'दिन चुनें',
        'check': 'जांचें',
        'best_time': 'जाने का सबसे अच्छा समय',
        'worst_time': 'इन महीनों से बचें',
        'life_events': 'जीवन सलाह',
        'waiting_time': 'अनुमानित प्रतीक्षा',
        'seasonal_map': 'मौसमी पैटर्न',
        'your_area': 'आपके क्षेत्र में',
        'easy': 'आसान',
        'moderate': 'सामान्य',
        'busy': 'व्यस्त',
        'very_busy': 'बहुत व्यस्त',
        'minutes': 'मिनट',
        'low_crowd': 'कम भीड़, सीधे अंदर जाएं!',
        'medium_crowd': 'थोड़ी प्रतीक्षा',
        'high_crowd': 'लंबी कतारें',
        'very_high_crowd': 'बहुत भीड़! किसी और दिन आएं',
        'marriage_advice': 'अभी शादी हुई? नाम अपडेट करें',
        'education_advice': 'पढ़ाई के लिए? पता अपडेट करें',
        'job_advice': 'नई नौकरी? मोबाइल अपडेट करें',
        'dependency_high': 'अधिकांश लोग इन महीनों में आते हैं',
        'dependency_low': 'पूरे साल में फैली हुई',
        'month_guide': 'महीने की जानकारी',
        'crowd_legend': 'भीड़ विवरण',
        'legend_low': 'कम – आसानी से प्रवेश',
        'legend_medium': 'मध्यम – कुछ प्रतीक्षा',
        'legend_high': 'अधिक – लंबी कतारें',
        'legend_very_high': 'बहुत अधिक – आज से बचें',
        'quick_tips': 'त्वरित सुझाव',
        'tip_1': '11 बजे से पहले जाएं',
        'tip_2': 'मूल दस्तावेज़ ले जाएं',
        'tip_3': 'सप्ताहांत और छुट्टियों से बचें',
        'tip_4': 'बायोमेट्रिक्स में अधिक समय लगता है',
        'months': ['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर'],
        'states': {
            'Andhra Pradesh': 'आंध्र प्रदेश',
            'Arunachal Pradesh': 'अरुणाचल प्रदेश',
            'Assam': 'असम',
            'Bihar': 'बिहार',
            'Chhattisgarh': 'छत्तीसगढ़',
            'Goa': 'गोवा',
            'Gujarat': 'गुजरात',
            'Haryana': 'हरियाणा',
            'Himachal Pradesh': 'हिमाचल प्रदेश',
            'Jharkhand': 'झारखंड',
            'Karnataka': 'कर्नाटक',
            'Kerala': 'केरल',
            'Madhya Pradesh': 'मध्य प्रदेश',
            'Maharashtra': 'महाराष्ट्र',
            'Manipur': 'मणिपुर',
            'Meghalaya': 'मेघालय',
            'Mizoram': 'मिजोरम',
            'Nagaland': 'नागालैंड',
            'Odisha': 'ओडिशा',
            'Punjab': 'पंजाब',
            'Rajasthan': 'राजस्थान',
            'Sikkim': 'सिक्किम',
            'Tamil Nadu': 'तमिल नाडु',
            'Telangana': 'तेलंगाना',
            'Tripura': 'त्रिपुरा',
            'Uttar Pradesh': 'उत्तर प्रदेश',
            'Uttarakhand': 'उत्तराखंड',
            'West Bengal': 'पश्चिम बंगाल',
        },
        'documents': {
            'Electricity Bill': 'बिजली का बिल',
            'Water Bill': 'पानी का बिल',
            'Rent Agreement': 'किराया समझौता',
            'Bank Passbook': 'बैंक पासबुक',
            'Marriage Certificate': 'विवाह प्रमाण पत्र',
            'Gazette Notification': 'राजपत्र अधिसूचना',
            'Birth Certificate': 'जन्म प्रमाण पत्र',
            'Mobile Number (OTP verification)': 'मोबाइल नंबर (OTP सत्यापन)',
            'No documents required (Biometric centre visit)': 'कोई दस्तावेज़ आवश्यक नहीं (बायोमेट्रिक केंद्र यात्रा)',
        },
        'documents_required': 'आवश्यक दस्तावेज़',
    },
    'తెలుగు': {
        'title': 'ఆధార్ సహాయకుడు',
        'subtitle': 'మీ ఆధార్ నవీకరించడానికి ఉత్తమ సమయం',
        'language': 'భాష',
        'location': 'మీ ప్రాంతం',
        'select_state': 'రాష్ట్రం ఎంచుకోండి',
        'select_district': 'జిల్లా ఎంచుకోండి',
        'update_type': 'మీరు ఏమి నవీకరించాలి?',
        'address': 'చిరునామా',
        'name': 'పేరు',
        'mobile': 'మొబైల్',
        'photo': 'ఫోటో',
        'fingerprint': 'వేలిముద్ర',
        'check_date': 'తేదీని తనిఖీ చేయండి',
        'select_month': 'నెల ఎంచుకోండి',
        'select_day': 'రోజు ఎంచుకోండి',
        'check': 'తనిఖీ',
        'best_time': 'ఉత్తమ సమయం',
        'worst_time': 'ఈ నెలలను తప్పించండి',
        'life_events': 'జీవిత సలహా',
        'waiting_time': 'నిరీక్షణ సమయం',
        'seasonal_map': 'కాలానుగుణ నమూనా',
        'your_area': 'మీ ప్రాంతంలో',
        'easy': 'సులభం',
        'moderate': 'మితమైన',
        'busy': 'రద్దీ',
        'very_busy': 'చాలా రద్దీ',
        'minutes': 'నిమిషాలు',
        'low_crowd': 'తక్కువ రద్దీ!',
        'medium_crowd': 'కొంత నిరీక్షణ',
        'high_crowd': 'పొడవైన వరుసలు',
        'very_high_crowd': 'చాలా రద్దీ! మరో రోజు రండి',
        'marriage_advice': 'పెళ్ళయ్యారా? పేరు నవీకరించండి',
        'education_advice': 'చదువుకు? చిరునామా నవీకరించండి',
        'job_advice': 'కొత్త ఉద్యోగం? మొబైల్ నవీకరించండి',
        'dependency_high': 'చాలా మంది ఈ నెలల్లో వస్తారు',
        'dependency_low': 'ఏడాది పొడవునా విస్తరించి ఉంది',
        'month_guide': 'నెల వారీ మార్గదర్శి',
        'crowd_legend': 'రద్దీ వివరాలు',
        'legend_low': 'తక్కువ – సులభంగా ప్రవేశించండి',
        'legend_medium': 'మితమైన – కొంత నిరీక్షణ',
        'legend_high': 'ఎక్కువ – పొడవైన వరుసలు',
        'legend_very_high': 'చాలా ఎక్కువ – నేడు తప్పించండి',
        'quick_tips': 'త్వరిత చిట్కాలు',
        'tip_1': '11 AM కు ముందు రండి',
        'tip_2': 'అసలు పత్రాలు తీసుకురండి',
        'tip_3': 'వారాంతాలు మరియు సెలవులను తప్పించండి',
        'tip_4': 'బయోమెట్రిక్స్ ఎక్కువ సమయం పడుతుంది',
        'months': ['జనవరి', 'ఫిబ్రవరి', 'మార్చి', 'ఏప్రిల్', 'మే', 'జూన్', 'జూలై', 'ఆగస్టు', 'సెప్టెంబర్', 'అక్టోబర్', 'నవంబర్', 'డిసెంబర్'],
        'states': {
            'Andhra Pradesh': 'ఆంధ్ర ప్రదేశ్',
            'Arunachal Pradesh': 'అరుణాచల్ ప్రదేశ్',
            'Assam': 'అస్సాం',
            'Bihar': 'బీహార్',
            'Chhattisgarh': 'ఛత్తీస్‌గఢ్',
            'Goa': 'గోవా',
            'Gujarat': 'గుజరాత్',
            'Haryana': 'హర్యానా',
            'Himachal Pradesh': 'హిమాచల్ ప్రదేశ్',
            'Jharkhand': 'జార్ఖండ్',
            'Karnataka': 'కర్ణాటక',
            'Kerala': 'కేరళ',
            'Madhya Pradesh': 'మధ్య ప్రదేశ్',
            'Maharashtra': 'మహారాష్ట్ర',
            'Manipur': 'మణిపూర్',
            'Meghalaya': 'మేఘాలయ',
            'Mizoram': 'మిజోరం',
            'Nagaland': 'నాగాలాండ్',
            'Odisha': 'ఒడిశా',
            'Punjab': 'పంజాబ్',
            'Rajasthan': 'రాజస్థాన్',
            'Sikkim': 'సిక్కిం',
            'Tamil Nadu': 'తమిళ నాడు',
            'Telangana': 'తెలంగాణ',
            'Tripura': 'త్రిపుర',
            'Uttar Pradesh': 'ఉత్తర ప్రదేశ్',
            'Uttarakhand': 'ఉత్తరాఖండ్',
            'West Bengal': 'పశ్చిమ బెంగాల్',
        },
        'documents': {
            'Electricity Bill': 'విద్యుత్ బిల్లు',
            'Water Bill': 'నీటి బిల్లు',
            'Rent Agreement': 'అద్దె ఒప్పందం',
            'Bank Passbook': 'బ్యాంక్ పాస్‌బుక్',
            'Marriage Certificate': 'వివాహ ధృవీకరణ పత్రం',
            'Gazette Notification': 'గెజిట్ నోటిఫికేషన్',
            'Birth Certificate': 'జననం ధృవీకరణ పత్రం',
            'Mobile Number (OTP verification)': 'మొబైల్ నంబర్ (OTP ధృవీకరణ)',
            'No documents required (Biometric centre visit)': 'పత్రాలు అవసరం లేదు (బయోమెట్రిక్ కేంద్ర సందర్శన)',
        },
        'documents_required': 'అవసరమైన పత్రాలు',
    },
    'தமிழ்': {
        'title': 'ஆதார் உதவி',
        'subtitle': 'ஆதார் புதுப்பிக்க சிறந்த நேரம்',
        'language': 'மொழி',
        'location': 'உங்கள் இடம்',
        'select_state': 'மாநிலம் தேர்வு',
        'select_district': 'மாவட்டம் தேர்வு',
        'update_type': 'என்ன புதுப்பிக்க வேண்டும்?',
        'address': 'முகவரி',
        'name': 'பெயர்',
        'mobile': 'மொபைல்',
        'photo': 'புகைப்படம்',
        'fingerprint': 'கைரேகை',
        'check_date': 'தேதி சரிபார்க்கவும்',
        'select_month': 'மாதம் தேர்வு',
        'select_day': 'நாள் தேர்வு',
        'check': 'சரிபார்',
        'best_time': 'சிறந்த நேரம்',
        'worst_time': 'தவிர்க்க வேண்டிய மாதங்கள்',
        'life_events': 'வாழ்க்கை ஆலோசனை',
        'waiting_time': 'காத்திருப்பு நேரம்',
        'seasonal_map': 'பருவகால முறை',
        'your_area': 'உங்கள் பகுதி',
        'easy': 'எளிது',
        'moderate': 'மிதமான',
        'busy': 'கூட்டம்',
        'very_busy': 'அதிக கூட்டம்',
        'minutes': 'நிமிடங்கள்',
        'low_crowd': 'குறைந்த கூட்டம்!',
        'medium_crowd': 'சிறிது காத்திருப்பு',
        'high_crowd': 'நீண்ட வரிசைகள்',
        'very_high_crowd': 'அதிக கூட்டம்! வேறு நாள் வாருங்கள்',
        'marriage_advice': 'திருமணமா? பெயர் புதுப்பிக்கவும்',
        'education_advice': 'படிப்பா? முகவரி புதுப்பிக்கவும்',
        'job_advice': 'புதிய வேலையா? மொபைல் புதுப்பிக்கவும்',
        'dependency_high': 'பலர் இந்த மாதங்களில் வருகிறார்கள்',
        'dependency_low': 'ஆண்டு முழுவதும் பரவி',
        'month_guide': 'மாத வழிகாட்டி',
        'crowd_legend': 'கூட்ட விவரம்',
        'legend_low': 'குறைவு – எளிதாக நுழையுங்கள்',
        'legend_medium': 'மிதமான – சிறிது காத்திருப்பு',
        'legend_high': 'அதிகம் – நீண்ட வரிசைகள்',
        'legend_very_high': 'மிக அதிகம் – இன்று தவிர்க்கவும்',
        'quick_tips': 'விரைவு குறிப்புகள்',
        'tip_1': '11 AM க்கு முன் வாருங்கள்',
        'tip_2': 'அசல் ஆவணங்களை எடுத்து வாருங்கள்',
        'tip_3': 'வார இறுதி மற்றும் விடுமுறைகளை தவிர்க்கவும்',
        'tip_4': 'பயோமெட்ரிக்ஸ் அதிக நேரம் எடுக்கும்',
        'months': ['ஜனவரி', 'பிப்ரவரி', 'மார்ச்', 'ஏப்ரல்', 'மே', 'ஜூன்', 'ஜூலை', 'ஆகஸ்ட்', 'செப்டம்பர்', 'அக்டோபர்', 'நவம்பர்', 'டிசம்பர்'],
        'states': {
            'Andhra Pradesh': 'ஆந்திரப் பிரதேசம்',
            'Arunachal Pradesh': 'அருணாசலப் பிரதேசம்',
            'Assam': 'அசாம்',
            'Bihar': 'பீகார்',
            'Chhattisgarh': 'சத்தீஸ்கர்',
            'Goa': 'கோவா',
            'Gujarat': 'குஜராத்',
            'Haryana': 'ஹரியானா',
            'Himachal Pradesh': 'இமாச்சலப் பிரதேசம்',
            'Jharkhand': 'ஜார்க்கண்ட்',
            'Karnataka': 'கர்நாடகா',
            'Kerala': 'கேரளா',
            'Madhya Pradesh': 'மத்தியப் பிரதேசம்',
            'Maharashtra': 'மகாராஷ்டிரா',
            'Manipur': 'மணிப்பூர்',
            'Meghalaya': 'மேகாலயா',
            'Mizoram': 'மிசோரம்',
            'Nagaland': 'நாகாலாந்து',
            'Odisha': 'ஒடிசா',
            'Punjab': 'பஞ்சாப்',
            'Rajasthan': 'ராஜஸ்தான்',
            'Sikkim': 'சிக்கிம்',
            'Tamil Nadu': 'தமிழ்நாடு',
            'Telangana': 'தெலங்கானா',
            'Tripura': 'திரிபுரா',
            'Uttar Pradesh': 'உத்தரப் பிரதேசம்',
            'Uttarakhand': 'உத்தரகண்ட்',
            'West Bengal': 'மேற்கு வங்காளம்',
        },
        'documents': {
            'Electricity Bill': 'மின்சாரம் பில்',
            'Water Bill': 'நீர் பில்',
            'Rent Agreement': 'வாடகை ஒப்பந்தம்',
            'Bank Passbook': 'வங்கி பாஸ்புக்',
            'Marriage Certificate': 'திருமண சான்றிதழ்',
            'Gazette Notification': 'அரசிதழ் அறிவிப்பு',
            'Birth Certificate': 'பிறப்பு சான்றிதழ்',
            'Mobile Number (OTP verification)': 'மொபைல் எண் (OTP சரிபார்ப்பு)',
            'No documents required (Biometric centre visit)': 'ஆவணங்கள் தேவையில்லை (பயோமெட்ரிக் மைய வருகை)',
        },
        'documents_required': 'தேவையான ஆவணங்கள்',
    },
    'ಕನ್ನಡ': {
        'title': 'ಆಧಾರ್ ಸಹಾಯ',
        'subtitle': 'ಆಧಾರ್ ನವೀಕರಿಸಲು ಉತ್ತಮ ಸಮಯ',
        'language': 'ಭಾಷೆ',
        'location': 'ನಿಮ್ಮ ಸ್ಥಳ',
        'select_state': 'ರಾಜ್ಯ ಆಯ್ಕೆ',
        'select_district': 'ಜಿಲ್ಲೆ ಆಯ್ಕೆ',
        'update_type': 'ಏನು ನವೀಕರಿಸಬೇಕು?',
        'address': 'ವಿಳಾಸ',
        'name': 'ಹೆಸರು',
        'mobile': 'ಮೊಬೈಲ್',
        'photo': 'ಫೋಟೋ',
        'fingerprint': 'ಫಿಂಗರ್‌ಪ್ರಿಂಟ್',
        'check_date': 'ದಿನಾಂಕ ಪರಿಶೀಲಿಸಿ',
        'select_month': 'ತಿಂಗಳು ಆಯ್ಕೆ',
        'select_day': 'ದಿನ ಆಯ್ಕೆ',
        'check': 'ಪರಿಶೀಲಿಸಿ',
        'best_time': 'ಉತ್ತಮ ಸಮಯ',
        'worst_time': 'ತಪ್ಪಿಸಬೇಕಾದ ತಿಂಗಳುಗಳು',
        'life_events': 'ಜೀವನ ಸಲಹೆ',
        'waiting_time': 'ನಿರೀಕ್ಷೆ ಸಮಯ',
        'seasonal_map': 'ಕಾಲೋಚಿತ ಮಾದರಿ',
        'your_area': 'ನಿಮ್ಮ ಪ್ರದೇಶ',
        'easy': 'ಸುಲಭ',
        'moderate': 'ಮಧ್ಯಮ',
        'busy': 'ಕಾರ್ಯನಿರತ',
        'very_busy': 'ತುಂಬಾ ಜನರು',
        'minutes': 'ನಿಮಿಷಗಳು',
        'low_crowd': 'ಕಡಿಮೆ ಜನ!',
        'medium_crowd': 'ಸ್ವಲ್ಪ ನಿರೀಕ್ಷೆ',
        'high_crowd': 'ಉದ್ದ ಸಾಲುಗಳು',
        'very_high_crowd': 'ತುಂಬಾ ಜನ! ಮತ್ತೊಂದು ದಿನ ಬನ್ನಿ',
        'marriage_advice': 'ಮದುವೆಯಾಗಿದ್ದೀರಾ? ಹೆಸರು ನವೀಕರಿಸಿ',
        'education_advice': 'ಅಧ್ಯಯನಕ್ಕಾಗಿ? ವಿಳಾಸ ನವೀಕರಿಸಿ',
        'job_advice': 'ಹೊಸ ಕೆಲಸ? ಮೊಬೈಲ್ ನವೀಕರಿಸಿ',
        'dependency_high': 'ಹೆಚ್ಚಿನವರು ಈ ತಿಂಗಳುಗಳಲ್ಲಿ ಬರುತ್ತಾರೆ',
        'dependency_low': 'ವರ್ಷದುದ್ದಕ್ಕೂ ಹರಡಿದೆ',
        'month_guide': 'ತಿಂಗಳ ಮಾರ್ಗದರ್ಶಿ',
        'crowd_legend': 'ಜನಸಂದಣಿ ವಿವರ',           
        'legend_low': 'ಕಡಿಮೆ – ಸುಲಭವಾಗಿ ಪ್ರವೇಶಿಸಿ',    
        'legend_medium': 'ಮಧ್ಯಮ – ಸ್ವಲ್ಪ ನಿರೀಕ್ಷೆ',      
        'legend_high': 'ಹೆಚ್ಚು – ದೀರ್ಘ ಸಾಲುಗಳು',        
        'legend_very_high': 'ಅತ್ಯಧಿಕ – ಇಂದು ತಪ್ಪಿಸಿ',   
        'quick_tips': 'ತ್ವರಿತ ಸಲಹೆಗಳು',              
        'tip_1': '11 AM ಮೊದಲು ಭೇಟಿ ನೀಡಿ',          
        'tip_2': 'ಮೂಲ ದಾಖಲೆಗಳನ್ನು ತರಿ',            
        'tip_3': 'ವಾರಾಂತ್ಯ ಮತ್ತು ರಜೆಗಳನ್ನು ತಪ್ಪಿಸಿ',
        'tip_4': 'ಬಯೋಮೆಟ್ರಿಕ್ಸ್ ಹೆಚ್ಚು ಸಮಯ ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ',
        'months': ['ಜನವರಿ', 'ಫೆಬ್ರವರಿ', 'ಮಾರ್ಚ್', 'ಏಪ್ರಿಲ್', 'ಮೇ', 'ಜೂನ್', 'ಜುಲೈ', 'ಆಗಸ್ಟ್', 'ಸೆಪ್ಟೆಂಬರ್', 'ಅಕ್ಟೋಬರ್', 'ನವೆಂಬರ್', 'ಡಿಸೆಂಬರ್'],
        'states': {
            'Andhra Pradesh': 'ಆಂಧ್ರ ಪ್ರದೇಶ',
            'Arunachal Pradesh': 'ಅರುಣಾಚಲ ಪ್ರದೇಶ',
            'Assam': 'ಅಸ್ಸಾಂ',
            'Bihar': 'ಬಿಹಾರ',
            'Chhattisgarh': 'ಛತ್ತೀಸ್‌ಗಢ',
            'Goa': 'ಗೋವಾ',
            'Gujarat': 'ಗುಜರಾತ್',
            'Haryana': 'ಹರಿಯಾಣ',
            'Himachal Pradesh': 'ಹಿಮಾಚಲ ಪ್ರದೇಶ',
            'Jharkhand': 'ಝಾರ್ಖಂಡ್',
            'Karnataka': 'ಕರ್ನಾಟಕ',
            'Kerala': 'ಕೇರಳ',
            'Madhya Pradesh': 'ಮಧ್ಯ ಪ್ರದೇಶ',
            'Maharashtra': 'ಮಹಾರಾಷ್ಟ್ರ',
            'Manipur': 'ಮಣಿಪುರ',
            'Meghalaya': 'ಮೇಘಾಲಯ',
            'Mizoram': 'ಮಿಜೋರಾಂ',
            'Nagaland': 'ನಾಗಾಲ್ಯಾಂಡ್',
            'Odisha': 'ಒಡಿಶಾ',
            'Punjab': 'ಪಂಜಾಬ್',
            'Rajasthan': 'ರಾಜಸ್ಥಾನ',
            'Sikkim': 'ಸಿಕ್ಕಿಂ',
            'Tamil Nadu': 'ತಮಿಳು ನಾಡು',
            'Telangana': 'ತೆಲಂಗಾಣ',
            'Tripura': 'ತ್ರಿಪುರ',
            'Uttar Pradesh': 'ಉತ್ತರ ಪ್ರದೇಶ',
            'Uttarakhand': 'ಉತ್ತರಾಖಂಡ್',
            'West Bengal': 'ಪಶ್ಚಿಮ ಬಂಗಾಳ',
        },
        'documents': {
            'Electricity Bill': 'ವಿದ್ಯುತ್ ಬಿಲ್',
            'Water Bill': 'ನೀರಿನ ಬಿಲ್',
            'Rent Agreement': 'ಬಾಡಿಗೆ ಒಪ್ಪಂದ',
            'Bank Passbook': 'ಬ್ಯಾಂಕ್ ಪಾಸ್‌ಬುಕ್',
            'Marriage Certificate': 'ವಿವಾಹ ಪ್ರಮಾಣಪತ್ರ',
            'Gazette Notification': 'ಗೆಜೆಟ್ ಅಧಿಸೂಚನೆ',
            'Birth Certificate': 'ಜನನ ಪ್ರಮಾಣಪತ್ರ',
            'Mobile Number (OTP verification)': 'ಮೊಬೈಲ್ ಸಂಖ್ಯೆ (OTP ಪರಿಶೀಲನೆ)',
            'No documents required (Biometric centre visit)': 'ದಾಖಲೆಗಳ ಅಗತ್ಯವಿಲ್ಲ (ಬಯೋಮೆಟ್ರಿಕ್ ಕೇಂದ್ರ ಭೇಟಿ)',
        },
        'documents_required': 'ಅಗತ್ಯವಿರುವ ದಾಖಲೆಗಳು',
    },
}

# ===== DOCUMENTS =====
DOCUMENTS_REQUIRED = {
    'address': [
        'Electricity Bill',
        'Water Bill',
        'Rent Agreement',
        'Bank Passbook'
    ],
    'name': [
        'Marriage Certificate',
        'Gazette Notification',
        'Birth Certificate'
    ],
    'mobile': [
        'Mobile Number (OTP verification)'
    ],
    'photo': [
        'No documents required (Biometric centre visit)'
    ],
    'fingerprint': [
        'No documents required (Biometric centre visit)'
    ]
}

# ===== GLOBAL VARIABLES =====
analysis_data = {}
current_language = 'English'

# ===== DATA LOADING =====
def load_data():
    global analysis_data
    
    print("Loading data...")
    
    enrolment1 = pd.read_csv('api_data_aadhar_enrolment_0_500000.csv')
    enrolment2 = pd.read_csv('api_data_aadhar_enrolment_500000_1000000.csv')
    enrolment3 = pd.read_csv('api_data_aadhar_enrolment_1000000_1006029.csv')
    enrolment = pd.concat([enrolment1, enrolment2, enrolment3], ignore_index=True)
    
    demographic1 = pd.read_csv('api_data_aadhar_demographic_0_500000.csv')
    demographic2 = pd.read_csv('api_data_aadhar_demographic_500000_1000000.csv')
    demographic3 = pd.read_csv('api_data_aadhar_demographic_1000000_1500000.csv')
    demographic4 = pd.read_csv('api_data_aadhar_demographic_1500000_2000000.csv')
    demographic5 = pd.read_csv('api_data_aadhar_demographic_2000000_2071700.csv')
    demographic = pd.concat([demographic1, demographic2, demographic3, demographic4, demographic5], ignore_index=True)
    
    biometric1 = pd.read_csv('api_data_aadhar_biometric_0_500000.csv')
    biometric2 = pd.read_csv('api_data_aadhar_biometric_500000_1000000.csv')
    biometric3 = pd.read_csv('api_data_aadhar_biometric_1000000_1500000.csv')
    biometric4 = pd.read_csv('api_data_aadhar_biometric_1500000_1861108.csv')
    biometric = pd.concat([biometric1, biometric2, biometric3, biometric4], ignore_index=True)
    
    enrolment['Date'] = pd.to_datetime(enrolment['date'], dayfirst=True)
    demographic['Date'] = pd.to_datetime(demographic['date'], dayfirst=True)
    biometric['Date'] = pd.to_datetime(biometric['date'], dayfirst=True)
    
    enrolment['Month'] = enrolment['Date'].dt.to_period('M')
    demographic['Month'] = demographic['Date'].dt.to_period('M')
    biometric['Month'] = biometric['Date'].dt.to_period('M')
    
    analysis_data = {
        'enrolment': enrolment,
        'demographic': demographic,
        'biometric': biometric,
    }
    
    print("Data loaded!")
    return True

def t(key):
    return TRANSLATIONS[current_language].get(key, key)

def translate_state(state_english):
    """Translate English state name to current language"""
    states_dict = t('states')
    return states_dict.get(state_english, state_english)

def translate_document(doc_english):
    """Translate English document name to current language"""
    docs_dict = t('documents')
    return docs_dict.get(doc_english, doc_english)

def get_english_state(state_translated):
    """Convert translated state name back to English for data lookup"""
    states_dict = t('states')
    for eng, trans in states_dict.items():
        if trans == state_translated:
            return eng
    return state_translated

# ===== MAIN APP =====
class AadhaarHelperApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title(t('title'))
        self.root.geometry("900x700")
        self.root.configure(bg="#212121")
        
        self.selected_state = tk.StringVar()
        self.selected_district = tk.StringVar()
        self.selected_update = tk.StringVar(value="address")
        self.selected_month = tk.StringVar()
        self.selected_day = tk.StringVar()
        self.state_mapping = {}  
        self.district_mapping = {}
        
        self.create_widgets()
        
    def create_widgets(self):
        header = tk.Frame(self.root, bg="#0A1E3F", height=100)
        header.pack(fill="x")
        
        tk.Label(header, text="🏛️ " + t('title'), 
                font=("Arial", 28, "bold"), fg="white", bg="#123A7A").pack(pady=10)
        tk.Label(header, text=t('subtitle'), 
                font=("Arial", 12), fg="white", bg="#4F7FD3").pack()
        
        lang_frame = tk.Frame(self.root, bg="#1A2F6B")
        lang_frame.pack(pady=10)
        
        tk.Label(lang_frame, text=t('language') + ":", 
                font=("Arial", 11), bg="#1A2F6B").pack(side="left", padx=5)
        
        languages = ['English', 'हिंदी', 'తెలుగు', 'தமிழ்', 'ಕನ್ನಡ']
        for lang in languages:
            btn = tk.Button(lang_frame, text=lang, font=("Arial", 9),
                           bg="#3E6FD8" if lang == current_language else "#2C4E9E",
                           fg="white" if lang == current_language else "black", 
                           relief="flat", padx=10, pady=5,
                           command=lambda l=lang: self.change_language(l))
            btn.pack(side="left", padx=2)
        
        main_canvas = tk.Canvas(self.root, bg="#0F1F3D", highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=main_canvas.yview)
        self.scrollable_frame = tk.Frame(main_canvas, bg="#162A52")
        
        self.scrollable_frame.bind("<Configure>", 
                                   lambda e: main_canvas.configure(scrollregion=main_canvas.bbox("all")))
        
        main_canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        main_canvas.configure(yscrollcommand=scrollbar.set)
        
        main_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.show_content()
    
    def change_language(self, lang):
        global current_language
        current_language = lang
        self.refresh_ui()
    
    def refresh_ui(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.create_widgets()
    
    def show_content(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        # ===== MAIN TWO-COLUMN LAYOUT =====
        main_container = tk.Frame(self.scrollable_frame, bg="#123A7A")
        main_container.pack(fill="both", expand=True)

        self.left_frame = tk.Frame(main_container, bg="#123A7A")
        self.left_frame.pack(side="left", fill="both", expand=True)

        self.right_frame = tk.Frame(main_container, bg="#123A7A")
        self.right_frame.pack(side="right", fill="y", padx=15)


        
        self.create_section(t('location'), "#2196F3")
        
        loc_frame = tk.Frame(self.left_frame, bg="#C0C4EC", padx=20, pady=15)
        loc_frame.pack(fill="x", padx=20, pady=10)
        
        # Get states in English and translate them
        states_english = sorted(analysis_data['enrolment']['state'].unique())
        states_translated = [translate_state(s) for s in states_english]
        
        # Create mapping
        self.state_mapping = dict(zip(states_translated, states_english))
        
        tk.Label(loc_frame, text="📍 " + t('select_state'), 
                font=("Arial", 11), bg="white").grid(row=0, column=0, sticky="w", pady=5)
        state_combo = ttk.Combobox(loc_frame, textvariable=self.selected_state, 
                                   values=states_translated, width=25, font=("Arial", 10))
        state_combo.grid(row=0, column=1, padx=10, pady=5)
        state_combo.bind('<<ComboboxSelected>>', self.update_districts)
        
        tk.Label(loc_frame, text="📍 " + t('select_district'), 
                font=("Arial", 11), bg="white").grid(row=1, column=0, sticky="w", pady=5)
        self.district_combo = ttk.Combobox(loc_frame, textvariable=self.selected_district, 
                                           width=25, font=("Arial", 10))
        self.district_combo.grid(row=1, column=1, padx=10, pady=5)
        self.district_combo.bind('<<ComboboxSelected>>', lambda e: self.update_recommendations())
        
        self.create_section(t('update_type'), "#1F3C88")
        
        update_frame = tk.Frame(self.left_frame, bg="#C0C4EC", padx=20, pady=15)
        update_frame.pack(fill="x", padx=20, pady=10)
        
        updates = [
            ('address', '🏠 ' + t('address')),
            ('name', '👤 ' + t('name')),
            ('mobile', '📱 ' + t('mobile')),
            ('photo', '📷 ' + t('photo')),
            ('fingerprint', '👆 ' + t('fingerprint'))
        ]
        
        for i, (value, label) in enumerate(updates):
            rb = tk.Radiobutton(update_frame, text=label, variable=self.selected_update,
                               value=value, font=("Arial", 11), bg="white",
                               selectcolor="#2E5AAC", command=self.update_recommendations)
            rb.grid(row=i//3, column=i%3, sticky="w", padx=15, pady=8)
        
        self.create_section(t('check_date'), "#243A73")
        
        date_frame = tk.Frame(self.left_frame, bg="#C0C4EC", padx=20, pady=15)
        date_frame.pack(fill="x", padx=20, pady=10)
        
        months = t('months')  # CHANGED - now uses translated months
        
        tk.Label(date_frame, text=t('select_month'), 
                font=("Arial", 11), bg="white").grid(row=0, column=0, padx=5)
        month_combo = ttk.Combobox(date_frame, textvariable=self.selected_month,
                                   values=months, width=12, font=("Arial", 10))
        month_combo.grid(row=0, column=1, padx=5)
        
        tk.Label(date_frame, text=t('select_day'), 
                font=("Arial", 11), bg="white").grid(row=0, column=2, padx=5)
        day_combo = ttk.Combobox(date_frame, textvariable=self.selected_day,
                                values=list(range(1, 32)), width=5, font=("Arial", 10))
        day_combo.grid(row=0, column=3, padx=5)
        
        check_btn = tk.Button(date_frame, text="✓ " + t('check'), 
                             font=("Arial", 11, "bold"), bg="#1E3FA3", fg="white",
                             relief="flat", padx=20, pady=8, command=self.check_specific_date)
        check_btn.grid(row=0, column=4, padx=10)
        
        self.results_frame = tk.Frame(self.left_frame, bg="#D6E4FF", padx=20, pady=15)
        self.results_frame.pack(fill="x", padx=20, pady=10)
        
        self.update_recommendations()

        right_panel = tk.Frame(self.right_frame, bg="#4A90E2", padx=15, pady=15)
        right_panel.pack(fill="y")

        legend_card = tk.Frame(self.right_frame, bg="#5C7AEA", padx=15, pady=15)
        legend_card.pack(fill="x", pady=(0, 15))

        tk.Label(
            legend_card,
            text="📊 " + t('crowd_legend'),  # CHANGED
            font=("Arial", 14, "bold"),
            bg="#D6E4FF",
            fg="#0A1E3F"
        ).pack(anchor="w", pady=5)

        legend_items = [
            "🟢 " + t('legend_low'),         # CHANGED
            "🟡 " + t('legend_medium'),      # CHANGED
            "🟠 " + t('legend_high'),        # CHANGED
            "🔴 " + t('legend_very_high')    # CHANGED
        ]

        for item in legend_items:
            tk.Label(
                legend_card,
                text=item,
                font=("Arial", 11),
                bg="#1F3C88"
            ).pack(anchor="w", pady=2)

        tk.Label(
            right_panel,
            text="💡 " + t('quick_tips'),    # CHANGED
            font=("Arial", 14, "bold"),
            bg="#E8F5E9",
            fg="#554FAB"
        ).pack(anchor="w", pady=5)

        tips = [
            "✔ " + t('tip_1'),               # CHANGED
            "✔ " + t('tip_2'),               # CHANGED
            "✔ " + t('tip_3'),               # CHANGED
            "✔ " + t('tip_4')                # CHANGED
        ]

        for tip in tips:
            tk.Label(
                right_panel,
                text=tip,
                font=("Arial", 11),
                bg="#4A90E2"
            ).pack(anchor="w", pady=3)
    
    def create_section(self, title, color):
        section = tk.Frame(self.left_frame, bg="#C0C4EC", padx=20, pady=15)
        section.pack(fill="x", padx=20, pady=(15, 0))
        
        tk.Label(self.left_frame, text=title, 
                font=("Arial", 14, "bold"), bg="#f5f5f5").pack(anchor="w", padx=25, pady=5)
    
    def update_districts(self, event=None):
        state_translated = self.selected_state.get()
        if state_translated:
            state_english = self.state_mapping.get(state_translated, state_translated)
            
            districts_english = sorted(analysis_data['enrolment'][
                analysis_data['enrolment']['state'] == state_english]['district'].unique())
            
           
            districts_translated = districts_english  
            
          
            self.district_mapping = dict(zip(districts_translated, districts_english))
            
            self.district_combo['values'] = districts_translated
        self.update_recommendations()
    
    def check_specific_date(self):
        month_name = self.selected_month.get()
        day = self.selected_day.get()
        
        if not month_name or not day:
            messagebox.showwarning("Warning", "Please select both month and day!")
            return
        
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        
        # Convert translated month name to month number
        months_list = t('months')
        try:
            month_num = months_list.index(month_name) + 1
        except ValueError:
            english_months = ['January', 'February', 'March', 'April', 'May', 'June',
                            'July', 'August', 'September', 'October', 'November', 'December']
            month_num = english_months.index(month_name) + 1
        
        date_str = f"2025-{month_num:02d}-{int(day):02d}"
        
        state_translated = self.selected_state.get()
        district_translated = self.selected_district.get()
        
        # Convert to English for data lookup
        state = self.state_mapping.get(state_translated, state_translated)
        district = self.district_mapping.get(district_translated, district_translated)
        
        df = analysis_data['enrolment'].copy()
        
        if state:
            df = df[df['state'] == state]
        if district:
            df = df[df['district'] == district]
        
        df_date = df[df['Date'] == date_str]
        
        activity_count = len(df_date)
        avg_daily = len(df) / 365 if len(df) > 0 else 1
        
        if activity_count < avg_daily * 0.7:
            crowd_icon = "🟢"
            crowd_text = t('low_crowd')
            crowd_color = "#4A90E2"
            wait_time = "10-15"
        elif activity_count < avg_daily * 1.2:
            crowd_icon = "🟡"
            crowd_text = t('medium_crowd')
            crowd_color = "#5C7AEA"
            wait_time = "20-30"
        elif activity_count < avg_daily * 1.5:
            crowd_icon = "🟠"
            crowd_text = t('high_crowd')
            crowd_color = "#2E5AAC"
            wait_time = "45-60"
        else:
            crowd_icon = "🔴"
            crowd_text = t('very_high_crowd')
            crowd_color = "#1F3C88"
            wait_time = "90+"
        
        result_card = tk.Frame(self.results_frame, bg="#C0C4EC", padx=25, pady=20)
        result_card.pack(fill="x", pady=10)
        self.show_documents_required(self.results_frame)
        
        tk.Label(result_card, text=f"{crowd_icon} {month_name} {day}, 2025", 
                font=("Arial", 16, "bold"), bg="white").pack(pady=5)
        
        tk.Label(result_card, text=crowd_text, 
                font=("Arial", 13), fg=crowd_color, bg="white").pack(pady=5)
        
        tk.Label(result_card, text=f"⏱️ {t('waiting_time')}: {wait_time} {t('minutes')}", 
                font=("Arial", 12), bg="white").pack(pady=5)
        
        if state_translated or district_translated:
            location_text = f"{t('your_area')}: {district_translated or state_translated}"
            tk.Label(result_card, text=location_text, 
                    font=("Arial", 10), fg="#666", bg="white").pack(pady=5)
    
    def update_recommendations(self):
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        
        update_type = self.selected_update.get()
        state = self.selected_state.get()
        district = self.selected_district.get()
        
        if update_type in ['address', 'name', 'mobile']:
            df = analysis_data['demographic'].copy()
        elif update_type in ['photo', 'fingerprint']:
            df = analysis_data['biometric'].copy()
        else:
            df = analysis_data['enrolment'].copy()
        
        if state:
            df = df[df['state'] == state]
        if district:
            df = df[df['district'] == district]
        
        monthly = df.groupby('Month').size()
        
        if len(monthly) == 0:
            tk.Label(self.results_frame, text="No data available", 
                    font=("Arial", 12), bg="#f5f5f5").pack(pady=20)
            return
        
        avg_activity = monthly.mean()
        best_months = monthly.nsmallest(3)
        worst_months = monthly.nlargest(3)
        
        best_card = tk.Frame(self.results_frame, bg="#D6E4FF", padx=20, pady=15)
        best_card.pack(fill="x", pady=10)
        
        tk.Label(best_card, text="✅ " + t('best_time'), 
                font=("Arial", 14, "bold"), fg="#1F3C88", bg="#C3D8FF").pack(anchor="w", pady=5)
        
        for month in best_months.index:
            tk.Label(best_card, text=f"🟢 {str(month)} - {t('easy')}", 
                    font=("Arial", 12), bg="#E3EDFF").pack(anchor="w", pady=3)
        
        worst_card = tk.Frame(self.results_frame, bg="#C7D6FF", padx=20, pady=15)
        worst_card.pack(fill="x", pady=10)
        
        tk.Label(worst_card, text="⚠️ " + t('worst_time'), 
                font=("Arial", 14, "bold"), fg="#243A73", bg="#B6CBFF").pack(anchor="w", pady=5)
        
        for month in worst_months.index:
            tk.Label(worst_card, text=f"🔴 {str(month)} - {t('very_busy')}", 
                    font=("Arial", 12), bg="#DCE7FF").pack(anchor="w", pady=3)
        
        life_card = tk.Frame(self.results_frame, bg="#E1EBFF", padx=20, pady=15)
        life_card.pack(fill="x", pady=10)
        
        tk.Label(life_card, text="💡 " + t('life_events'), 
                font=("Arial", 14, "bold"), fg="#1A3E7A", bg="#CFE0FF").pack(anchor="w", pady=5)
        
        if update_type == 'name':
            advice = "💍 " + t('marriage_advice')
        elif update_type == 'address':
            advice = "🎓 " + t('education_advice')
        elif update_type == 'mobile':
            advice = "💼 " + t('job_advice')
        else:
            advice = "📋 Update when convenient"
        
        tk.Label(life_card, text=advice, 
                font=("Arial", 12), bg="#E9F1FF").pack(anchor="w", pady=3)
        
        seasonal_card = tk.Frame(self.results_frame, bg="#DDE8FF", padx=20, pady=15)
        seasonal_card.pack(fill="x", pady=10)
        
        tk.Label(seasonal_card, text="📊 " + t('seasonal_map'), 
                font=("Arial", 14, "bold"), fg="#1E3FA3", bg="#C4D8FF").pack(anchor="w", pady=5)
        
        top_3_pct = (monthly.nlargest(3).sum() / monthly.sum()) * 100
        
        bar_frame = tk.Frame(seasonal_card, bg="#E6EFFF")
        bar_frame.pack(fill="x", pady=10)
        
        filled_width = int(top_3_pct * 4)
        
        tk.Label(bar_frame, text="", bg="#3E6FD8", width=filled_width, height=2).pack(side="left")
        tk.Label(bar_frame, text="", bg="#BFD3FF", width=400-filled_width, height=2).pack(side="left")
        
        tk.Label(seasonal_card, text=f"{top_3_pct:.0f}% in top 3 months", 
                font=("Arial", 11), bg="#D6E4FF").pack(anchor="w", pady=5)
        
        if top_3_pct > 50:
            dependency_text = "🔴 " + t('dependency_high')
            dependency_color = "#1F3C88"
        else:
            dependency_text = "🟢 " + t('dependency_low')
            dependency_color = "#2E5AAC"
        
        tk.Label(seasonal_card, text=dependency_text, 
                font=("Arial", 11), fg=dependency_color, bg="#D6E4FF").pack(anchor="w", pady=3)
        
        cal_card = tk.Frame(self.results_frame, bg="#C0C4EC", padx=20, pady=15)
        cal_card.pack(fill="x", pady=10)
        
        tk.Label(cal_card, text="📅 " + t('month_guide'), 
                font=("Arial", 14, "bold"), bg="white").pack(anchor="w", pady=5)
        
        months_grid = tk.Frame(cal_card, bg="#C0C4EC")
        months_grid.pack(fill="x", pady=10)
        
        for i, month in enumerate(monthly.index):
            stress = (monthly[month] / avg_activity) * 100
            
            if stress < 90:
                color = "#4A90E2"
                icon = "🟢"
                label = t('easy')
            elif stress < 110:
                color = "#5C7AEA"
                icon = "🟡"
                label = t('moderate')
            elif stress < 130:
                color = "#2E5AAC"
                icon = "🟠"
                label = t('busy')
            else:
                color = "#1F3C88"
                icon = "🔴"
                label = t('very_busy')
            
            month_box = tk.Frame(months_grid, bg=color, padx=10, pady=8)
            month_box.grid(row=i//3, column=i%3, padx=5, pady=5, sticky="ew")
            
            tk.Label(month_box, text=f"{icon} {str(month)}", 
                    font=("Arial", 10, "bold"), bg=color, fg="white").pack()
            tk.Label(month_box, text=label, 
                    font=("Arial", 9), bg=color, fg="white").pack()
        
        for col in range(3):
            months_grid.grid_columnconfigure(col, weight=1)
    
    def run(self):
        self.root.mainloop()

    def show_documents_required(self, parent_frame):
        update_type = self.selected_update.get()
        docs = DOCUMENTS_REQUIRED.get(update_type, [])

        doc_card = tk.Frame(parent_frame, bg="#5C7AEA", padx=20, pady=15)
        doc_card.pack(fill="x", pady=10)

        tk.Label(
            doc_card,
            text="📄 Documents Required",
            font=("Arial", 14, "bold"),
            bg="#D6E4FF",
            fg="#0A1E3F"
        ).pack(anchor="w", pady=5)

        for doc in docs:
            tk.Label(
                doc_card,
                text=f"• {doc}",
                font=("Arial", 11),
                bg="#D6E4FF"
            ).pack(anchor="w", pady=2)

        

# ===== MAIN EXECUTION =====
if __name__ == "__main__":
    print("=" * 70)
    print("AADHAAR CITIZEN HELPER - STARTING")
    print("=" * 70)
    
    if load_data():
        print("\nLaunching app...")
        app = AadhaarHelperApp()
        app.run()
    else:
        print("Error loading data!")