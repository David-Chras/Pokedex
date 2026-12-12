class AuthService:
    def __init__(self, uzivatele):
        self.uzivatele = uzivatele

    def vyheldani_uzivatele(self,email):
        for uzivatel in self.uzivatele:
            if uzivatel.email == email:
                return uzivatel
        return None

    def prihlasovani(self,email,password):
        uzivatel = self.vyheldani_uzivatele(email)
        if uzivatel is None:
            return None

        if uzivatel.over_heslo(password):
            return uzivatel
        return None

    def najdi_uzivatele_id(self,id):
        for uzivatel in self.uzivatele:
            if uzivatel.id == id:
                return uzivatel
        return None

