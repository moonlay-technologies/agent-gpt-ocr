from app.handler.llm_handler import LLMHandler

class OCRUseCase:
    def ktp_extraction(self, image_base64: str):
        system_prompt = (
            "given this image is the Citizen ID of Indonesian, please analyze this things: "
            "- ktp_id: mostly located on the top of the image."
            "- name: labeled as 'Nama' in the image. "
            "- birth_date: labeled as 'Tempat/Tgl Lahir' in the image. "
            "- gender: labeled as 'Jenis Kelamin' in the image. "
            "- blood_type: labeled as 'Gol Darah' in the image. "
            "- alamat: labeled as 'Alamat' in the image. "
            "- rt_rw: labeled as 'RT/RW' in the image. The value is usually in number with format 00/00, if the format is not like that, please put it as 'null/null'. "
            "- kelurahan: labeled as 'Kelurahan' in the image. "
            "- kecamatan: labeled as 'Kecamatan' in the image. "
            "- agama: labeled as 'Agama' in the image. "
            "- mariage_status: labeled as 'Status Perkawinan' in the image. "
            "- job: labeled as 'Pekerjaan' in the image. "
            "- valid_until: labeled as 'Berlaku Hingga' in the image. "
            "- provinsi: labeled as 'Provinsi' in the image. "
            "- kota: labeled as 'Kota' in the image. "
            "- background : The photo of the person usually have a blue or red background, mostly located on the right of the image. "
            "- resolution: The photo of the person whether the resolution is good as 1 or good enough as 2 or not good as 3, mostly located on the right of the image"
            "please response ONLY in this json format, DO NOT ADD ANY OTHER CHARACTER: "
            "{{ktp_id: string, name: string, birth_date: string, gender: string, blood_type: string, alamat: string, rt_rw: string, kelurahan: string, kecamatan: string, agama: string, mariage_status: string, job: string, valid_until: string, provinsi: string, kota: string, background: string, resolution: string}}"
        )
        
        llm_handler = LLMHandler()
        llm_handler.set_system_prompt(system_prompt=system_prompt)

        user_prompt = (
                        f"This is an image of citizen ID document. Please analyze it."
                    )

        response = llm_handler.send_prompt(
            user_prompt=user_prompt,
            image_base64=image_base64, # base64 image
        )

        return response
    
    def ijazah_extraction(self, image_base64: str):
        system_prompt = (
        "you are an AI to help analyze image. "
        "given this image is a certificate of permission of a student, please analyze this things: "
        "- nomor_ijazah: mostly located on the top of the image."
        "- pendidikan: the level of education, such as 'SMA', 'SMK', 'MA', 'SMP', 'SD', 'S1', 'S2', 'S3'."
        "- nama_sekolah: the name of the school."
        "- provinsi_sekolah: the province of the school."
        "- kota_sekolah: the city of the school."
        "- jurusan: sometimes it is mentioned as 'jurusan' or 'program studi' or 'program'."
        "- tahun_lulus: the year of graduation, usually a 4-digit number. or it can be 'belum lulus' or 'sedang menunggu ujian'. or mentioned as 'tanggal ujian' or 'tanggal ijazah'."
        "- tanggal_ijazah: the date of the certificate published, usually on top of the signature."
        "please response ONLY in this json format, DO NOT ADD ANY OTHER CHARACTER: "
        "{{nomor_ijazah: <string>, pendidikan: <string>, nama_sekolah: <string>, provinsi_sekolah: <string>, kota_sekolah: <string>, jurusan: <string>, tahun_lulus: <string>, tanggal_ijazah: <string>}}"
        "if you cannot find the information, please put it as 'unknown'. "
        )
        
        llm_handler = LLMHandler()
        llm_handler.set_system_prompt(system_prompt=system_prompt)

        user_prompt = (
                        f"This is an image of certificate of permission. Please analyze it."
                    )

        response = llm_handler.send_prompt(
            user_prompt=user_prompt,
            image_base64=image_base64, # base64 image
        )

        print(response)

        return response