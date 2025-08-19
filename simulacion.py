
class BaseDatosSimulada:
    def __init__(self):
        self.__registros = self.__crear_base()

    def __crear_base(self):
        return [
            {
                "id": 1,
                "mensaje": "EL-FUTURO-TE-PERTENECE-A-TI,-CREALO-CON-CADA-DECISION.***",
                "mision_1": "Eliminar espacios al inicio.",
                "mision_2": "Reemplazar guiones por espacios.",
                "mision_3": "Eliminar caracteres especiales al final."
            },
            {
                "id": 2,
                "mensaje": "lA pAcIeNcIa Es uNa fOrMa dE eSpErAr aVeNtUrAs.",
                "mision_1": "Normalizar espacios dobles.",
                "mision_2": "Corregir la capitalización del titulo.",
                "mision_3": "Verificar el punto final."
            },
            # ...
            {
                "id": 8,
                "mensaje": "uNa sOnRiSa Es uN pUeNtE pArA eL cOrAzOn.",
                "mision_1": "Normalizar espacios dobles.",
                "mision_2": "Corregir la capitalización del titulo.",
                "mision_3": "Verificar el punto final."
            }
        ]

    def calcular_pk(self, consecutivo):
        return (consecutivo % 42) + 1

    def obtener_mensaje_por_pk(self, pk):
        for registro in self.__registros:
            if registro["id"] == pk:
                return registro
        raise ValueError("Registro no encontrado en la base de datos.")
