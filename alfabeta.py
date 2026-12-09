import math
import joc


def minimax_alfa_beta(stare, adancime_maxima):
    """Intoarce mutarea aleasa de calculator."""
    actiune, _ = valoare_maxima(stare, -math.inf, math.inf, 0, adancime_maxima)
    return actiune


def valoare_maxima(stare, alfa, beta, adancime_curenta, adancime_maxima):
    if adancime_curenta >= adancime_maxima or joc.este_terminala(stare):
        return None, joc.evaluare(stare)

    val_max, actiune_optima = -math.inf, None
    for actiune in joc.actiuni(stare):
        _, val = valoare_minima(joc.stare_succesoare(stare, actiune), alfa, beta,
                                adancime_curenta + 1, adancime_maxima)
        if val_max < val:
            val_max, actiune_optima = val, actiune
        if val_max >= beta:
            return actiune_optima, val_max
        alfa = max(val_max, alfa)
    return actiune_optima, val_max


def valoare_minima(stare, alfa, beta, adancime_curenta, adancime_maxima):
    if adancime_curenta >= adancime_maxima or joc.este_terminala(stare):
        return None, joc.evaluare(stare)

    val_min, actiune_optima = math.inf, None
    for actiune in joc.actiuni(stare):
        _, val = valoare_maxima(joc.stare_succesoare(stare, actiune), alfa, beta,
                                adancime_curenta + 1, adancime_maxima)
        if val_min > val:
            val_min, actiune_optima = val, actiune
        if alfa >= val_min:
            return actiune_optima, val_min
        beta = min(val_min, beta)
    return actiune_optima, val_min
