
from Caezar import CaesarCipher


#рабочие тесты
def test_encrypt_simple():
    cipher = CaesarCipher(3)
    assert cipher.encrypt("А") == "Г"


def test_decrypt_simple():
    cipher = CaesarCipher(3)
    assert cipher.decrypt("Г") == "А"


def test_encrypt_word():
    cipher = CaesarCipher(3)
    assert cipher.encrypt("РОБЕРТ ЛОКАМП") == "УСДЗУХ ОСНГПТ"


def test_decrypt_word():
    cipher = CaesarCipher(3)
    assert cipher.decrypt("УСДЗУХ ОСНГПТ") == "РОБЕРТ ЛОКАМП"

#этот тест срабатывает, тк программа ширует только русские буквы
def test_decrypt_with_non_rus_alphabet_characters():
    cipher = CaesarCipher(3)
    assert cipher.decrypt("HELLO, HOW ARE YOU?") == "HELLO, HOW ARE YOU?"  

#нерабочие тесты
def test_encrypt_with_non_alphabet_characters():
    cipher = CaesarCipher(3)
    assert cipher.encrypt("ПРИВЕТ, КАК ДЕЛА?") == "ТУЛГЖХ, НДН ЖЗОД?"

  
    

