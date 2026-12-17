def style(mot: str , couleur: str = "VERT") -> str:

        if not isinstance(couleur , str) :

                raise TypeError("Entrer un style sous forme de chaine de caracter svp !")

        toutes_couleurs = {
        
        "RESET" :  "\033[0m",
        
        "GRAS": "\033[1m",

        "SOULIGNE": "\033[4m",

        "CLIGNOTE": "\033[5m",

        "NOIR": "\033[0;30m",

        "ROUGE": "\033[0;31m",

        "VERT": "\033[0;32m",

        "JAUNE": "\033[0;33m",

        "BLEU": "\033[0;34m",

        "VIOLET": "\033[0;35m",

        "CYAN": "\033[0;36m",

        "BLANC": "\033[0;37m",

        "gras_ROUGE": "\033[1;31m",

        "gras_VERT": "\033[1;32m",

        "gras_JAUNE": "\033[1;33m",

        "gras_BLEU": "\033[1;34m",

        "gras_CYAN": "\033[1;36m",

        "gras_BLANC": "\033[1;37m",

        "fond_ROUGE": "\033[41m",

        "fond_VERT": "\033[42m",

        "fond_JAUNE": "\033[43m",

        "fond_BLEU": "\033[44m",

        "fond_VIOLET" : "\033[45m",

        "fond_CYAN" : "\033[46m",

        "fond_BLANC" : "\033[47m"
        }

        if couleur not in toutes_couleurs:

                raise KeyError("Nous n'avons pas ce style !")

        return (f"{toutes_couleurs[couleur]}{mot}{toutes_couleurs["RESET"]}")
