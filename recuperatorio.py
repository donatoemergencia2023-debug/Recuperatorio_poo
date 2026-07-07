import wx


class Ventana(wx.Frame):

    def __init__(self):
        super().__init__(None, title="Hamburguesas Mc Pilar", size=(550,300))
        panel = wx.Panel(self)

        # Diccionario: hamburguesa -> precio
        self.precios = {
            "Hamburguesa con queso": 8.50,
            "Hamburguesa con panceta": 10.25,
            "Hamburguesa completa": 12.75,
            "Hamburguesa doble": 15.00,
            "Hamburguesa vegetariana": 9.75,
            "Hamburguesa BBQ": 11.50}

        texto = wx.StaticText(panel,label="Seleccioná la hamburguesa que quieras pedir:") 

        self.combo = wx.ComboBox(panel,choices=list(self.precios.keys()),style=wx.CB_READONLY)
        self.combo.SetSelection(0)

        boton = wx.Button(panel, label="Comprar")
        boton.Bind(wx.EVT_BUTTON, self.mostrar_pedido)

        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.Add(texto, 0, wx.ALL, 10)
        sizer.Add(self.combo, 0, wx.ALL | wx.EXPAND, 10)
        sizer.Add(boton, 0, wx.ALL | wx.CENTER, 10)
        panel.SetSizer(sizer)
        self.Centre()


    def mostrar_pedido(self, event):

        hamburguesa = self.combo.GetValue()
        precio = self.precios[hamburguesa]

        mensaje = (f"Pedido: {hamburguesa}\n"f"Precio total: ${precio:.2f}")

        dialogo = wx.MessageDialog(self,mensaje,"Detalle pedido",wx.OK | wx.ICON_INFORMATION)
        dialogo.ShowModal()
        dialogo.Destroy()


app = wx.App()
ventana = Ventana()
ventana.Show()
app.MainLoop()