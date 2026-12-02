"""Fonctions pour empêcher une fusion nucléaire."""


def is_criticality_balanced(temperature, neutrons_emitted):
    """Verify criticality is balanced.

    Paramètres :
        température (int ou float) : La valeur de la température en kelvin.
        neutrons_emit (int ou float) : Le nombre de neutrons émis par seconde.

    Retours :
        bool : La criticité est-elle équilibrée ?

    Remarque :
        Un réacteur est dit équilibré en criticité s’il satisfait aux conditions suivantes :
            - La température est inférieure à 800 K.
            - Le nombre de neutrons émis par seconde est supérieur à 500.
            - Le produit de la température et des neutrons émis par seconde est inférieur à 500 000.

    """

    return temperature < 800 and neutrons_emitted > 500 and temperature * neutrons_emitted < 500000


def reactor_efficiency(voltage, current, theoretical_max_power):
    """Assess reactor efficiency zone.

    Parameters:
        voltage (int or float): Voltage value.
        current (int or float): Current value.
        theoretical_max_power (int or float): The power level that corresponds to a 100% efficiency.

    Returns:
        str: One of ('green', 'orange', 'red', or 'black').

    Note:
        Efficiency can be grouped into 4 bands:
            1. green -> efficiency of 80% or more,
            2. orange -> efficiency of less than 80% but at least 60%,
            3. red -> efficiency below 60%, but still 30% or more,
            4. black ->  less than 30% efficient.

        The percentage value is calculated as
        (generated power/ theoretical max power)*100
        where generated power = voltage * current
    """
    percentage = ((voltage * current) / theoretical_max_power) * 100

    if 30 > percentage:
        return 'black'
    elif 30 <= percentage < 60:
        return 'red'
    elif 60 <= percentage < 80:
        return 'orange'
    else :
        return 'green'

    


def fail_safe(temperature, neutrons_produced_per_second, threshold):
    """Évaluez et renvoyez le code d’état du réacteur.

    Paramètres :
        température (int ou float) : La valeur de la température en kelvin.
        neutrons_produced_per_second (int ou float) : Le flux de neutrons.
        seuil (int ou float) : le seuil de la catégorie.

    Retours :
        str : L'un des ('FAIBLE', 'NORMAL', 'DANGER').

    Remarque :
        1. « FAIBLE » -> « température * neutrons par seconde » < 90 % du « seuil »
        2. 'NORMAL' -> `température * neutrons par seconde` +/- 10% du `seuil`
        3. « DANGER » -> « température * neutrons par seconde » n'est pas dans les plages indiquées ci-dessus
    """
    
    value = temperature * neutrons_produced_per_second
    
    if value < threshold * 0.9:
        return 'LOW'
    elif value <= threshold * 1.1:
        return 'NORMAL'
    else :
        return 'DANGER'
