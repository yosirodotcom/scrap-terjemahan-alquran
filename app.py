import os
import json
import requests
from bs4 import BeautifulSoup
from flask import Flask, render_template, jsonify

app = Flask(__name__)

DATA_DIR = 'data'
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

HTML_CONTENT = """
<ol id="tabel-surat"><li style="margin-left:-10px;"><a href="https://tafsirweb.com/37082-surat-al-fatihah-lengkap.html">Al-Fatihah</a></li><li style="margin-left:-10px;"><a href="https://tafsirweb.com/37098-surat-al-baqarah-lengkap.html">Al-Baqarah</a></li><li style="margin-left:-10px;"><a href="https://tafsirweb.com/37100-surat-ali-imran-lengkap.html">Ali ‘Imran</a></li><li style="margin-left:-10px;"><a href="https://tafsirweb.com/37121-surat-an-nisa-lengkap.html">An-Nisa</a></li><li style="margin-left:-10px;"><a href="https://tafsirweb.com/37104-surat-al-maidah-lengkap.html">Al-Ma’idah</a></li><li style="margin-left:-10px;"><a href="https://tafsirweb.com/37106-surat-al-anam-lengkap.html">Al-An’am</a></li><li style="margin-left:-10px;"><a href="https://tafsirweb.com/37108-surat-al-araf-lengkap.html">Al-A’raf</a></li><li style="margin-left:-10px;"><a href="https://tafsirweb.com/37110-surat-al-anfal-lengkap.html">Al-Anfal</a></li><li style="margin-left:-10px;"><a href="https://tafsirweb.com/37112-surat-at-taubah-lengkap.html">At-Taubah</a></li><li><a href="https://tafsirweb.com/37114-surat-yunus-lengkap.html">Yunus</a></li><li><a href="https://tafsirweb.com/37116-surat-hud-lengkap.html">Hud</a></li><li><a href="https://tafsirweb.com/37118-surat-yusuf-lengkap.html">Yusuf</a></li><li><a href="https://tafsirweb.com/37123-surat-ar-rad-lengkap.html">Ar-Ra’d</a></li><li><a href="https://tafsirweb.com/37125-surat-ibrahim-lengkap.html">Ibrahim</a></li><li><a href="https://tafsirweb.com/37127-surat-al-hijr-lengkap.html">Al-Hijr</a></li><li><a href="https://tafsirweb.com/37129-surat-an-nahl-lengkap.html">An-Nahl</a></li><li><a href="https://tafsirweb.com/37131-surat-al-isra-lengkap.html">Al-Isra</a></li><li><a href="https://tafsirweb.com/37133-surat-al-kahfi-lengkap.html">Al-Kahfi</a></li><li><a href="https://tafsirweb.com/37135-surat-maryam-lengkap.html">Maryam</a></li><li><a href="https://tafsirweb.com/37137-surat-thaha-lengkap.html">Thaha</a></li><li><a href="https://tafsirweb.com/37141-surat-al-anbiya-lengkap.html">Al-Anbiya</a></li><li><a href="https://tafsirweb.com/37143-surat-al-hajj-lengkap.html">Al-Hajj</a></li><li><a href="https://tafsirweb.com/37145-surat-al-muminun-lengkap.html">Al-Mu’minun</a></li><li><a href="https://tafsirweb.com/37147-surat-an-nur-lengkap.html">An-Nur</a></li><li><a href="https://tafsirweb.com/37149-surat-al-furqon-lengkap.html">Al-Furqan</a></li><li><a href="https://tafsirweb.com/37151-surat-asy-syuara-lengkap.html">Asy-Syu’ara</a></li><li><a href="https://tafsirweb.com/37153-surat-an-naml-lengkap.html">An-Naml</a></li><li><a href="https://tafsirweb.com/37155-surat-al-qashash-lengkap.html">Al-Qashash</a></li><li><a href="https://tafsirweb.com/37157-surat-al-ankabut-lengkap.html">Al-‘Ankabut</a></li><li><a href="https://tafsirweb.com/37159-surat-ar-rum-lengkap.html">Ar-Rum</a></li><li><a href="https://tafsirweb.com/37161-surat-luqman-lengkap.html">Luqman</a></li><li><a href="https://tafsirweb.com/37163-surat-as-sajdah-lengkap.html">As-Sajdah</a></li><li><a href="https://tafsirweb.com/37165-surat-al-ahzab-lengkap.html">Al-Ahzab</a></li><li><a href="https://tafsirweb.com/37167-surat-saba-lengkap.html">Saba</a></li><li><a href="https://tafsirweb.com/37169-surat-fathir-lengkap.html">Fatir</a></li><li><a href="https://tafsirweb.com/37171-surat-yasin-lengkap.html">Yasin</a></li><li><a href="https://tafsirweb.com/37235-surat-ash-shaffat-lengkap.html">As-Saffat</a></li><li><a href="https://tafsirweb.com/37237-surat-shad-lengkap.html">Shad</a></li><li><a href="https://tafsirweb.com/37239-surat-az-zumar-lengkap.html">Az-Zumar</a></li><li><a href="https://tafsirweb.com/37242-surat-al-mumin-lengkap.html">Al-Mu’min</a></li><li><a href="https://tafsirweb.com/37244-surat-fushshilat-lengkap.html">Fussilat</a></li><li><a href="https://tafsirweb.com/37247-surat-asy-syura-lengkap.html">Asy-Syura</a></li><li><a href="https://tafsirweb.com/37249-surat-az-zukhruf-lengkap.html">Az-Zukhruf</a></li><li><a href="https://tafsirweb.com/37251-surat-ad-dukhan-lengkap.html">Ad-Dukhan</a></li><li><a href="https://tafsirweb.com/37253-surat-al-jatsiyah-lengkap.html">Al-Jatsiyah</a></li><li><a href="https://tafsirweb.com/37255-surat-al-ahqaf-lengkap.html">Al-Ahqaf</a></li><li><a href="https://tafsirweb.com/37257-surat-muhammad-lengkap.html">Muhammad</a></li><li><a href="https://tafsirweb.com/37260-surat-al-fath-lengkap.html">Al-Fath</a></li><li><a href="https://tafsirweb.com/37262-surat-al-hujurat-lengkap.html">Al-Hujurat</a></li><li><a href="https://tafsirweb.com/37264-surat-qaf-lengkap.html">Qaf</a></li><li><a href="https://tafsirweb.com/37266-surat-adz-dzariyat-lengkap.html">Az-Zariyat</a></li><li><a href="https://tafsirweb.com/37268-surat-ath-thur-lengkap.html">At-Tur</a></li><li><a href="https://tafsirweb.com/37270-surat-an-najm-lengkap.html">An-Najm</a></li><li><a href="https://tafsirweb.com/37272-surat-al-qamar-lengkap.html">Al-Qamar</a></li><li><a href="https://tafsirweb.com/37274-surat-ar-rahman-lengkap.html">Ar-Rahman</a></li><li><a href="https://tafsirweb.com/37276-surat-al-waqiah-lengkap.html">Al-Waqi’ah</a></li><li><a href="https://tafsirweb.com/37278-surat-al-hadid-lengkap.html">Al-Hadid</a></li><li><a href="https://tafsirweb.com/37290-surat-al-mujadalah-lengkap.html">Al-Mujadalah</a></li><li><a href="https://tafsirweb.com/37292-surat-al-hasyr-lengkap.html">Al-Hasyr</a></li><li><a href="https://tafsirweb.com/37294-surat-al-mumtahanah-lengkap.html">Al-Mumtahanah</a></li><li><a href="https://tafsirweb.com/37296-surat-ash-shaff-lengkap.html">As-Shaff</a></li><li><a href="https://tafsirweb.com/37298-surat-al-jumuah-lengkap.html">Al-Jumu’ah</a></li><li><a href="https://tafsirweb.com/37300-surat-al-munafiqun-lengkap.html">Al-Munafiqun</a></li><li><a href="https://tafsirweb.com/37302-surat-at-taghabun-lengkap.html">At-Taghabun</a></li><li><a href="https://tafsirweb.com/37304-surat-at-thalaq-lengkap.html">At-Talaq</a></li><li><a href="https://tafsirweb.com/37306-surat-at-tahrim-lengkap.html">At-Tahrim</a></li><li><a href="https://tafsirweb.com/37308-surat-al-mulk-lengkap.html">Al-Mulk</a></li><li><a href="https://tafsirweb.com/37310-surat-al-qalam-lengkap.html">Al-Qalam</a></li><li><a href="https://tafsirweb.com/37312-surat-al-haqqah-lengkap.html">Al-Haqqah</a></li><li><a href="https://tafsirweb.com/37314-surat-al-maarij-lengkap.html">Al-Ma’arij</a></li><li><a href="https://tafsirweb.com/37317-surat-nuh-lengkap.html">Nuh</a></li><li><a href="https://tafsirweb.com/37319-surat-al-jin-lengkap.html">Al-Jin</a></li><li><a href="https://tafsirweb.com/37321-surat-al-muzzammil-lengkap.html">Al-Muzzammil</a></li><li><a href="https://tafsirweb.com/37323-surat-al-muddatstsir-lengkap.html">Al-Muddatstsir</a></li><li><a href="https://tafsirweb.com/37325-surat-al-qiyamah-lengkap.html">Al-Qiyamah</a></li><li><a href="https://tafsirweb.com/37327-surat-al-insan-lengkap.html">Al-Insan</a></li><li><a href="https://tafsirweb.com/37330-surat-al-mursalat-lengkap.html">Al-Mursalat</a></li><li><a href="https://tafsirweb.com/37332-surat-an-naba-lengkap.html">An-Naba</a></li><li><a href="https://tafsirweb.com/37334-surat-an-naziat-lengkap.html">An-Nazi’at</a></li><li><a href="https://tafsirweb.com/37336-surat-abasa-lengkap.html">‘Abasa</a></li><li><a href="https://tafsirweb.com/37338-surat-at-takwir-lengkap.html">At-Takwir</a></li><li><a href="https://tafsirweb.com/37340-surat-al-infithar-lengkap.html">Al-Infitar</a></li><li><a href="https://tafsirweb.com/37342-surat-al-muthaffifin-lengkap.html">Al-Muthaffifin</a></li><li><a href="https://tafsirweb.com/37344-surat-al-insyiqaq-lengkap.html">Al-Insyiqaq</a></li><li><a href="https://tafsirweb.com/37346-surat-al-buruj-lengkap.html">Al-Buruj</a></li><li><a href="https://tafsirweb.com/37348-surat-ath-thariq-lengkap.html">At-Tariq</a></li><li><a href="https://tafsirweb.com/37350-surat-al-ala-lengkap.html">Al-A’la</a></li><li><a href="https://tafsirweb.com/37352-surat-al-ghasyiyyah-lengkap.html">Al-Ghasyiyah</a></li><li><a href="https://tafsirweb.com/37354-surat-al-fajr-lengkap.html">Al-Fajr</a></li><li><a href="https://tafsirweb.com/37356-surat-al-balad-lengkap.html">Al-Balad</a></li><li><a href="https://tafsirweb.com/37358-surat-asy-syams-lengkap.html">Asy-Syams</a></li><li><a href="https://tafsirweb.com/37360-surat-al-lail-lengkap.html">Al-Lail</a></li><li><a href="https://tafsirweb.com/37362-surat-adh-dhuha-lengkap.html">Ad-Dhuha</a></li><li><a href="https://tafsirweb.com/37364-surat-al-insyirah-lengkap.html">Al-Insyirah</a></li><li><a href="https://tafsirweb.com/37367-surat-at-tin-lengkap.html">At-Tin</a></li><li><a href="https://tafsirweb.com/37371-surat-al-alaq-lengkap.html">Al-‘Alaq</a></li><li><a href="https://tafsirweb.com/37373-surat-al-qadr-lengkap.html">Al-Qadr</a></li><li><a href="https://tafsirweb.com/37375-surat-al-bayyinah-lengkap.html">Al-Bayyinah</a></li><li><a href="https://tafsirweb.com/37377-surat-az-zalzalah-lengkap.html">Az-Zalzalah</a></li><li><a href="https://tafsirweb.com/37379-surat-al-adiyat-lengkap.html">Al-‘Adiyat</a></li><li><a href="https://tafsirweb.com/37381-surat-al-qariah-lengkap.html">Al-Qari’ah</a></li><li><a href="https://tafsirweb.com/37383-surat-at-takatsur-lengkap.html">At-Takatsur</a></li><li><a href="https://tafsirweb.com/37385-surat-al-ashr-lengkap.html">Al-‘Ashr</a></li><li><a href="https://tafsirweb.com/37387-surat-al-humazah-lengkap.html">Al-Humazah</a></li><li><a href="https://tafsirweb.com/37390-surat-al-fil-lengkap.html">Al-Fil</a></li><li><a href="https://tafsirweb.com/37392-surat-quraisy-lengkap.html">Quraisy</a></li><li><a href="https://tafsirweb.com/37394-surat-al-maun-lengkap.html">Al-Ma’un</a></li><li><a href="https://tafsirweb.com/37396-surat-al-kautsar-lengkap.html">Al-Kautsar</a></li><li><a href="https://tafsirweb.com/37398-surat-al-kafirun-lengkap.html">Al-Kafirun</a></li><li><a href="https://tafsirweb.com/37400-surat-an-nashr-lengkap.html">An-Nasr</a></li><li><a href="https://tafsirweb.com/37402-surat-al-lahab-lengkap.html">Al-Lahab</a></li><li><a href="https://tafsirweb.com/37404-surat-al-ikhlas-lengkap.html">Al-Ikhlas</a></li><li><a href="https://tafsirweb.com/37406-surat-al-falaq-lengkap.html">Al-Falaq</a></li><li><a href="https://tafsirweb.com/37408-surat-an-naas-lengkap.html">An-Nas</a></li></ol>
"""

links = []
def parse_html_content():
    soup = BeautifulSoup(HTML_CONTENT, 'html.parser')
    tags = soup.find_all('a')
    for i, tag in enumerate(tags, 1):
        links.append({
            "id": i,
            "name": tag.text.strip(),
            "url": tag['href']
        })

parse_html_content()

@app.route('/')
def index():
    scraped_ids = []
    for link in links:
        if os.path.exists(f"{DATA_DIR}/{link['id']}.json"):
            scraped_ids.append(link['id'])
    return render_template('index.html', surahs=links, scraped_ids=scraped_ids)

@app.route('/api/scrape/<int:surah_id>', methods=['POST'])
def scrape_surah(surah_id):
    surah = next((s for s in links if s['id'] == surah_id), None)
    if not surah:
        return jsonify({"error": "Surah not found"}), 404
        
    try:
        response = requests.get(surah['url'])
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        
        terjemah_tags = soup.find_all('p', class_='text_Terjemah')
        results = []
        
        for p in terjemah_tags:
            for strong in p.find_all('strong'):
                strong.decompose()
            for a in p.find_all('a', class_='nomor_ayat_per_surat'):
                a.decompose()
            
            text = p.get_text(strip=True)
            if text:
                results.append(text)
                
        with open(f"{DATA_DIR}/{surah_id}.json", 'w', encoding='utf-8') as f:
            json.dump({"name": surah["name"], "url": surah["url"], "verses": results}, f, ensure_ascii=False, indent=2)
            
        return jsonify({"success": True, "message": f"Scraped {surah['name']}", "verses_count": len(results)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/surah/<int:surah_id>')
def view_surah(surah_id):
    file_path = f"{DATA_DIR}/{surah_id}.json"
    if not os.path.exists(file_path):
        return "Surah not scraped yet", 404
        
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    return render_template('surah.html', data=data, surah_id=surah_id)

@app.route('/bookmarks')
def bookmarks():
    return render_template('bookmarks.html', surahs=links)

if __name__ == '__main__':
    app.run(debug=True, port=8000)
