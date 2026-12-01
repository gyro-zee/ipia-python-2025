from django.db import models

# =============================================
# Modelo Principal (Pokemon)
# Fusión de Estadisticas (1:1) por simplicidad y eficiencia
# =============================================
class Pokemon(models.Model):
    # Campos base de Pokemon (Incluye la clave primaria)
    pokedex_number = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)
    japanese_name = models.CharField(max_length=100)
    
    # Corregido de 'classfication' a 'classification'
    classification = models.CharField(max_length=100) 
    is_legendary = models.BooleanField(default=False)
    
    # Datos Físicos
    height_m = models.DecimalField(max_digits=4, decimal_places=2)
    weight_kg = models.DecimalField(max_digits=5, decimal_places=2)
    generation = models.IntegerField()
    
    # Datos de Crianza/Captura
    percentage_male = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    experience_growth = models.IntegerField()
    capture_rate = models.IntegerField()
    base_egg_steps = models.IntegerField()
    base_happiness = models.IntegerField()
    
    # Estadísticas Base (Fusionadas de la tabla Estadisticas)
    base_total = models.IntegerField()
    hp = models.IntegerField()
    attack = models.IntegerField()
    defense = models.IntegerField()
    sp_attack = models.IntegerField()
    sp_defense = models.IntegerField()
    speed = models.IntegerField()

    class Meta:
        verbose_name = "Pokémon"
        verbose_name_plural = "Pokémon"
        ordering = ['pokedex_number']

    def __str__(self):
        return f"{self.pokedex_number} - {self.name}"

# =============================================
# Relaciones N:M (Many-to-Many)
# =============================================

# Tabla de Tipos (Tipo)
class Type(models.Model):
    # Django creará automáticamente 'id' como clave primaria.
    # Usaremos 'id_tipo' si se desea mantener la estructura original, 
    # pero el uso de 'id' automático es más común en Django.
    id_tipo = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)
    
    # Relación Many-to-Many con Pokemon, gestionada implícitamente por Django
    pokemon = models.ManyToManyField(Pokemon, through='PokemonType', related_name='types') 

    class Meta:
        verbose_name = "Tipo"
        verbose_name_plural = "Tipos"

    def __str__(self):
        return self.name

# Tabla Intermedia para N:M: Pokemon_Tipo (Explicit Through Model)
class PokemonType(models.Model):
    # Uso de ForeignKey que automáticamente enlaza las claves primarias
    pokemon = models.ForeignKey(Pokemon, on_delete=models.CASCADE)
    type = models.ForeignKey(Type, on_delete=models.CASCADE)

    class Meta:
        # Define la clave primaria compuesta original (pokedex_number, id_tipo)
        unique_together = (('pokemon', 'type'),)
        verbose_name = "Pokémon-Tipo"
        verbose_name_plural = "Pokémon-Tipos"


# Tabla de Habilidades (Habilidades)
class Ability(models.Model):
    id_habilidad = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)
    
    # Relación Many-to-Many con Pokemon
    pokemon = models.ManyToManyField(Pokemon, through='PokemonAbility', related_name='abilities')

    class Meta:
        verbose_name = "Habilidad"
        verbose_name_plural = "Habilidades"

    def __str__(self):
        return self.name

# Tabla Intermedia para N:M: Pokemon_Habilidad (Explicit Through Model)
class PokemonAbility(models.Model):
    pokemon = models.ForeignKey(Pokemon, on_delete=models.CASCADE)
    ability = models.ForeignKey(Ability, on_delete=models.CASCADE)

    class Meta:
        # Define la clave primaria compuesta original
        unique_together = (('pokemon', 'ability'),)
        verbose_name = "Pokémon-Habilidad"
        verbose_name_plural = "Pokémon-Habilidades"

# =============================================
# Matriz de Efectividad de Tipos (Tipo vs Tipo)
# =============================================
class TypeEffectiveness(models.Model):
    # Las referencias son a la tabla Type (Tipo)
    # Se usa related_name para evitar conflictos en las relaciones recursivas
    attacker = models.ForeignKey(
        Type, 
        on_delete=models.CASCADE, 
        related_name='attacking_effectiveness', 
        verbose_name='Tipo Atacante'
    )
    defender = models.ForeignKey(
        Type, 
        on_delete=models.CASCADE, 
        related_name='defending_effectiveness', 
        verbose_name='Tipo Defensor'
    )
    # Multiplicador (0.0, 0.5, 1.0, 2.0)
    multiplier = models.DecimalField(max_digits=3, decimal_places=2)

    class Meta:
        # Define la clave primaria compuesta original (atacante_id, defensor_id)
        unique_together = (('attacker', 'defender'),)
        verbose_name = "Efectividad de Tipo"
        verbose_name_plural = "Efectividades de Tipos"

    def __str__(self):
        return f"{self.attacker.name} vs {self.defender.name}: x{self.multiplier}"