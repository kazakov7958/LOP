alfabet = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"

class CaesarCipher:
    def __init__(self, smeshenie):
        self.smeshenie = smeshenie
        self.alfabet = alfabet
        self.n = len(self.alfabet)
    
    def encrypt(self, message):
        itog = ''
        for i in message.upper():
            number = self.alfabet.find(i)
            if number != -1:
                new_number = (number + self.smeshenie) % self.n
                itog += self.alfabet[new_number]
            else:
                itog += i
        return itog
    
    def decrypt(self, message):
        itog = ''
        for i in message.upper():
            number = self.alfabet.find(i)
            if number != -1:
                new_number = (number - self.smeshenie) % self.n
                itog += self.alfabet[new_number]
            else:
                itog += i
        return itog

if __name__ == "__main__":
    smeshenie = int(input("Введите смещение:"))
    message = input("Введите сообщение:")
    zadanie = input("1-Зашифровать\n2-Расшифровать\nВыберите действие:")
    
    cipher = CaesarCipher(smeshenie)
    if zadanie == '1':
        encrypted_message = cipher.encrypt(message)
        print("Зашифрованное сообщение:", encrypted_message)
    elif zadanie == '2':
        decrypted_message = cipher.decrypt(message)
        print("Расшифрованное сообщение:", decrypted_message)
    
    with open("output.txt", "w", encoding="utf-8") as file:
        if zadanie == '1':
            file.write(f"Зашифрованное сообщение: {encrypted_message}")
        elif zadanie == '2':
            file.write(f"Расшифрованное сообщение: {decrypted_message}")
    