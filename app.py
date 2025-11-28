
import tkinter as tk
from tkinter import ttk, messagebox
import storage
from models import Equipment

print(">>> ARQUIVO CORRETO (APP.PY) <<<")

# Colors
BG = "#6E6A72"
CARD_BG = "#444444"
BTN_BG = "#FFFF00"
BTN_FG = "#000000"
TEXT_FG = "#FFFFFF"
GLOW = "#FFFACD"

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simulador de Consumo")
        self.geometry("980x680")
        self.configure(bg=BG)
        self._setup_style()
        self._build_start_screen()

    def _setup_style(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except:
            pass
        style.configure('.', background=BG, foreground=TEXT_FG, fieldbackground=CARD_BG)
        style.configure('TFrame', background=BG)
        style.configure('TLabel', background=BG, foreground=TEXT_FG, font=("Segoe UI", 12))
        style.configure('TButton', background=BTN_BG, foreground=BTN_FG, padding=12, borderwidth=3, relief='flat', font=("Segoe UI", 14, "bold"))
        style.map('TButton', background=[('active', '#FFFF66')])
        # ===== TREEVIEW (Tabela) =====
        style.configure("Treeview", background=BG, foreground=BTN_BG, fieldbackground=BG, bordercolor=GLOW, borderwidth=1, font=("Segoe UI", 12))
        style.configure("Treeview.Heading", background=BTN_BG, foreground=BTN_FG, font=("Segoe UI", 12, "bold"), borderwidth=1)
        style.map("Treeview", background=[("selected", "#FFFF33")], foreground=[("selected", "#000000")])

    def _build_start_screen(self):
        for w in self.winfo_children(): w.destroy()
        frame = ttk.Frame(self); frame.place(relx=0.5, rely=0.5, anchor='center')
        ttk.Label(frame, text="Bem-vindo à Calculadora de Consumo", font=("Segoe UI", 24, "bold")).pack(pady=(0,30))
        ttk.Button(frame, text="Entrar", command=self._enter_app).pack(pady=10, ipadx=30, ipady=10)
        ttk.Button(frame, text="Sair", command=self.destroy).pack(pady=10, ipadx=30, ipady=10)

    def _enter_app(self):
        for w in self.winfo_children(): w.destroy()
        self._build_home()

        
    def _build_home(self):
        for w in self.winfo_children():
            w.destroy()

        # Frame principal
        home_frame = ttk.Frame(self)
        home_frame.pack(fill="both", expand=True)

        # Container centralizado
        container = ttk.Frame(home_frame)
        container.place(relx=0.5, rely=0.5, anchor="center")

        # Título
        title = ttk.Label(
            container,
            text="Home",
            font=("Segoe UI", 28, "bold")
        )
        title.pack(pady=(0, 30))

        # Botões
        ttk.Button(
            container,
            text="Gerenciar Equipamentos",
            width=30,
            command=self._abrir_equipamentos
        ).pack(pady=10)

        ttk.Button(
            container,
            text="Gerenciar Residências",
            width=30,
            command=self._abrir_residencias
        ).pack(pady=10)

        ttk.Button(
            container,
            text="Simular Consumo",
            width=30,
            command=self._abrir_simulacao
        ).pack(pady=10)

        ttk.Button(
            container,
            text="Sobre / RAD",
            width=30,
            command=self._abrir_sobre
        ).pack(pady=10)

        ttk.Button(
            container,
            text="Sair",
            width=20,
            command=self.destroy
        ).pack(pady=(30, 0))


    def _abrir_equipamentos(self):
        for w in self.winfo_children(): w.destroy()
        frame = ttk.Frame(self); frame.pack(fill='both', expand=True, padx=12, pady=12)
        ttk.Label(frame, text="Gerenciar Equipamentos", font=("Segoe UI", 22, "bold")).pack(pady=8)
        toolbar = ttk.Frame(frame); toolbar.pack(fill='x', pady=6)
        ttk.Button(toolbar, text="+ Adicionar", width=12, command=self._eq_add_dialog).pack(side='left', padx=4)
        ttk.Button(toolbar, text="Editar", width=12, command=self._eq_edit_dialog).pack(side='left', padx=4)
        ttk.Button(toolbar, text="Excluir", width=12, command=self._eq_delete).pack(side='left', padx=4)
        ttk.Button(toolbar, text="Voltar", width=12, command=self._build_home).pack(side='right', padx=4)

        cols = ('name','brand','power_w','power_kwh')
        self.eq_table = ttk.Treeview(frame, columns=cols, show='headings')
        self.eq_table["style"] = "Treeview"
        self.eq_table.heading('name', text='Nome'); self.eq_table.heading('brand', text='Marca')
        self.eq_table.heading('power_w', text='Potência (W)'); self.eq_table.heading('power_kwh', text='Potência (kWh)')
        self.eq_table.column('name', width=320, anchor='w'); self.eq_table.column('brand', width=150, anchor='w')
        self.eq_table.column('power_w', width=100, anchor='center'); self.eq_table.column('power_kwh', width=100, anchor='center')
        self.eq_table.pack(fill='both', expand=True, pady=(6,0))

        self._eq_reload()

    def _eq_reload(self):
        lista = storage.load_equipment()
        for item in self.eq_table.get_children():
            self.eq_table.delete(item)
        for e in lista:
            self.eq_table.insert('', 'end', values=(e.name, e.brand, f"{e.power_w:.0f}", f"{e.power_kwh:.3f}"))

    def _eq_add_dialog(self):
        win = tk.Toplevel(self); win.title('Adicionar Equipamento'); win.geometry('420x300'); win.grab_set()
        ttk.Label(win, text='Nome:').pack(pady=6); nome = ttk.Entry(win); nome.pack(fill='x', padx=12)
        ttk.Label(win, text='Marca:').pack(pady=6); marca = ttk.Entry(win); marca.pack(fill='x', padx=12)
        ttk.Label(win, text='Potência (W):').pack(pady=6); watts = ttk.Entry(win); watts.pack(fill='x', padx=12)
        def salvar():
            try:
                n = nome.get().strip(); m = marca.get().strip(); w = float(watts.get())
                if n == '': raise Exception('Nome obrigatório')
                storage.add_equipment(n, m, w)
                win.destroy(); self._eq_reload()
            except Exception as ex:
                messagebox.showerror('Erro', str(ex))
        ttk.Button(win, text='Salvar', command=salvar).pack(pady=14)

    def _eq_edit_dialog(self):
        sel = self.eq_table.selection()
        if not sel:
            messagebox.showwarning('Aviso', 'Selecione um equipamento.')
            return
        vals = self.eq_table.item(sel[0], 'values')
        old_name = vals[0]
        win = tk.Toplevel(self); win.title('Editar Equipamento'); win.geometry('420x320'); win.grab_set()
        ttk.Label(win, text='Nome:').pack(pady=6); nome = ttk.Entry(win); nome.insert(0, vals[0]); nome.pack(fill='x', padx=12)
        ttk.Label(win, text='Marca:').pack(pady=6); marca = ttk.Entry(win); marca.insert(0, vals[1]); marca.pack(fill='x', padx=12)
        ttk.Label(win, text='Potência (W):').pack(pady=6); watts = ttk.Entry(win); watts.insert(0, vals[2]); watts.pack(fill='x', padx=12)
        def salvar():
            try:
                n = nome.get().strip(); m = marca.get().strip(); w = float(watts.get())
                storage.edit_equipment(old_name, n, m, w)
                win.destroy(); self._eq_reload()
            except Exception as ex:
                messagebox.showerror('Erro', str(ex))
        ttk.Button(win, text='Salvar', command=salvar).pack(pady=14)

    def _eq_delete(self):
        sel = self.eq_table.selection()
        if not sel:
            messagebox.showwarning('Aviso', 'Selecione um equipamento.')
            return
        vals = self.eq_table.item(sel[0], 'values'); name = vals[0]
        if messagebox.askyesno('Confirmar', f"Excluir '{name}'?"):
            storage.delete_equipment(name); self._eq_reload()

    def _res_reload(self):
        lista = storage.load_residences()

        for item in getattr(self, "res_table").get_children():
            self.res_table.delete(item)

        for r in lista:
            self.res_table.insert("", "end", values=(
                r.name, f"{r.tariff:.4f}", r.note
            ))


    def _abrir_residencias(self):
        for w in self.winfo_children():
            w.destroy()

        frame = ttk.Frame(self)
        frame.pack(fill="both", expand=True, padx=20, pady=20)

        ttk.Label(frame, text="Gerenciar Residências", font=("Segoe UI", 22, "bold")).pack(pady=10)

        # TOOLBAR
        toolbar = ttk.Frame(frame)
        toolbar.pack(fill="x", pady=10)

        ttk.Button(toolbar, text="+ Adicionar", width=15, command=self._res_add_dialog).pack(side="left", padx=5)
        ttk.Button(toolbar, text="Editar", width=15, command=self._res_edit_dialog).pack(side="left", padx=5)
        ttk.Button(toolbar, text="Excluir", width=15, command=self._res_delete).pack(side="left", padx=5)
        ttk.Button(toolbar, text="Voltar", width=15, command=self._build_home).pack(side="right", padx=5)

        # TABELA
        cols = ("name", "tariff", "note")
        self.res_table = ttk.Treeview(frame, columns=cols, show="headings")

        self.res_table.heading("name", text="Nome da Residência")
        self.res_table.heading("tariff", text="Tarifa (R$/kWh)")
        self.res_table.heading("note", text="Observação")

        self.res_table.column("name", width=300, anchor="w")
        self.res_table.column("tariff", width=140, anchor="center")
        self.res_table.column("note", width=300, anchor="w")

        self.res_table.pack(fill="both", expand=True)

        self._res_reload()

    def _res_add_dialog(self):
        win = tk.Toplevel(self)
        win.title("Adicionar Residência")
        win.geometry("400x280")
        win.grab_set()

        ttk.Label(win, text="Nome:").pack(pady=5)
        nome = ttk.Entry(win); nome.pack(fill="x", padx=15)

        ttk.Label(win, text="Tarifa (R$/kWh):").pack(pady=5)
        tarifa = ttk.Entry(win); tarifa.pack(fill="x", padx=15)

        ttk.Label(win, text="Observação:").pack(pady=5)
        note = ttk.Entry(win); note.pack(fill="x", padx=15)

        def salvar():
            try:
                n = nome.get().strip()
                t = float(tarifa.get())
                nt = note.get().strip()
                if n == "":
                    raise Exception("Nome obrigatório.")

                storage.add_residence(n, t, nt)
                win.destroy()
                self._res_reload()

            except Exception as e:
                messagebox.showerror("Erro", str(e))

        ttk.Button(win, text="Salvar", command=salvar).pack(pady=20)

    def _res_edit_dialog(self):
        sel = self.res_table.selection()
        if not sel:
            messagebox.showwarning("Aviso", "Selecione uma residência.")
            return

        valores = self.res_table.item(sel[0], "values")
        old_name = valores[0]

        win = tk.Toplevel(self)
        win.title("Editar Residência")
        win.geometry("400x280")
        win.grab_set()

        ttk.Label(win, text="Nome:").pack(pady=5)
        nome = ttk.Entry(win); nome.insert(0, valores[0]); nome.pack(fill="x", padx=15)

        ttk.Label(win, text="Tarifa (R$/kWh):").pack(pady=5)
        tarifa = ttk.Entry(win); tarifa.insert(0, valores[1]); tarifa.pack(fill="x", padx=15)

        ttk.Label(win, text="Observação:").pack(pady=5)
        note = ttk.Entry(win); note.insert(0, valores[2]); note.pack(fill="x", padx=15)

        def salvar():
            try:
                n = nome.get().strip()
                t = float(tarifa.get())
                nt = note.get().strip()

                storage.edit_residence(old_name, n, t, nt)
                win.destroy()
                self._res_reload()

            except Exception as e:
                messagebox.showerror("Erro", str(e))

        ttk.Button(win, text="Salvar", command=salvar).pack(pady=20)

    def _res_delete(self):
        sel = self.res_table.selection()
        if not sel:
            messagebox.showwarning("Aviso", "Selecione uma residência.")
            return

        valores = self.res_table.item(sel[0], "values")
        nome = valores[0]

        if messagebox.askyesno("Confirmar", f"Excluir '{nome}'?"):
            storage.delete_residence(nome)
            self._res_reload()
            
    # ----------------- SIMULAÇÃO (WIZARD) -----------------
    def _sim_reset(self):
        # estado da simulação
        self.sim_residence = None            # Residence object
        self.sim_residence_tariff = 0.0
        self.sim_selected_equipment = []     # list of Equipment objects
        self.sim_usage = {}                  # name -> (hours_per_day, days_per_month)
        # frame onde o wizard vive
        self.sim_frame = None

    def _abrir_simulacao(self):
        # entry point
        for w in self.winfo_children(): w.destroy()
        self._sim_reset()
        self._sim_step1()

    def _sim_clear_frame(self):
        if getattr(self, "sim_frame", None):
            self.sim_frame.destroy()
        self.sim_frame = ttk.Frame(self)
        self.sim_frame.pack(fill="both", expand=True, padx=16, pady=12)

    # ----------------- STEP 1: escolher residência -----------------
    def _sim_step1(self):
        self._sim_clear_frame()

        ttk.Label(self.sim_frame, text="Simulação — Passo 1/4: Escolha a Residência",
                  font=("Segoe UI", 16, "bold")).pack(pady=(6,12))

        row = ttk.Frame(self.sim_frame); row.pack(pady=8, fill="x", padx=8)
        ttk.Label(row, text="Residência:", width=12).pack(side="left")
        residences = storage.load_residences()
        names = [r.name for r in residences]

        self.sim_res_combo = ttk.Combobox(row, values=names, state="readonly")
        self.sim_res_combo.pack(side="left", fill="x", expand=True)

        # show tariff
        tariff_row = ttk.Frame(self.sim_frame); tariff_row.pack(fill="x", padx=8, pady=(8,0))
        self.sim_tariff_label = ttk.Label(tariff_row, text="Tarifa (R$/kWh): —")
        self.sim_tariff_label.pack(anchor="w")

        def on_res_select(evt=None):
            sel = self.sim_res_combo.get()
            r = next((x for x in residences if x.name == sel), None)
            if r:
                self.sim_residence = r
                self.sim_residence_tariff = float(r.tariff)
                self.sim_tariff_label.config(text=f"Tarifa (R$/kWh): R$ {self.sim_residence_tariff:.4f}")
        self.sim_res_combo.bind("<<ComboboxSelected>>", on_res_select)

        # Bottom nav
        nav = ttk.Frame(self.sim_frame); nav.pack(fill="x", pady=16, padx=8)
        ttk.Button(nav, text="Voltar", command=self._build_home).pack(side="left")
        def go_next():
            if not getattr(self, "sim_residence", None):
                messagebox.showwarning("Aviso", "Selecione uma residência para continuar.")
                return
            self._sim_step2()
        ttk.Button(nav, text="Próximo →", command=go_next).pack(side="right")

    # ----------------- STEP 2: selecionar equipamentos -----------------
    def _sim_step2(self):
        self._sim_clear_frame()
        ttk.Label(self.sim_frame, text="Simulação — Passo 2/4: Selecione Equipamentos",
                font=("Segoe UI", 16, "bold")).pack(pady=(6,12))

        cols_frame = ttk.Frame(self.sim_frame)
        cols_frame.pack(fill="both", expand=True, padx=8, pady=6)

        # LEFT TABLE (DISPONÍVEIS)
        left = ttk.Frame(cols_frame)
        left.pack(side="left", fill="both", expand=True, padx=(0,6))

        ttk.Label(left, text="Disponíveis").pack(anchor="w")

        self.sim_available_tv = ttk.Treeview(
            left,
            columns=("info1", "info2"),
            show="headings",
            height=12
        )

        self.sim_available_tv.heading("info1", text="Equipamento / Marca")
        self.sim_available_tv.heading("info2", text="Equipamento / Potência")

        self.sim_available_tv.column("info1", width=240, anchor="w")
        self.sim_available_tv.column("info2", width=200, anchor="w")

        self.sim_available_tv.pack(fill="both", expand=True)

        # RIGHT TABLE (SELECIONADOS)
        right = ttk.Frame(cols_frame)
        right.pack(side="left", fill="both", expand=True, padx=(6,0))

        ttk.Label(right, text="Selecionados").pack(anchor="w")

        self.sim_selected_tv = ttk.Treeview(
            right,
            columns=("info1", "info2"),
            show="headings",
            height=12
        )

        self.sim_selected_tv.heading("info1", text="Equipamento / Marca")
        self.sim_selected_tv.heading("info2", text="Equipamento / Potência")

        self.sim_selected_tv.column("info1", width=240, anchor="w")
        self.sim_selected_tv.column("info2", width=200, anchor="w")

        self.sim_selected_tv.pack(fill="both", expand=True)

        # LOAD list
        self.sim_all_equips = storage.load_equipment()
        for e in self.sim_all_equips:
            self.sim_available_tv.insert(
                "",
                "end",
                iid=e.name,
                values=(
                    f"{e.name} — {e.brand}",
                    f"{e.name} — {e.power_w:.0f} W"
                )
            )

        # MIDDLE BUTTONS
        mid = ttk.Frame(cols_frame)
        mid.pack(side="left", fill="y")

        def add_one():
            sel = self.sim_available_tv.selection()
            if not sel:
                messagebox.showwarning("Aviso", "Selecione um equipamento para adicionar.")
                return

            for iid in sel:
                if iid in [x.name for x in self.sim_selected_equipment]:
                    continue
                e = next((x for x in self.sim_all_equips if x.name == iid), None)
                if e:
                    self.sim_selected_equipment.append(e)
                    self.sim_selected_tv.insert(
                        "",
                        "end",
                        iid=e.name,
                        values=(
                            f"{e.name} — {e.brand}",
                            f"{e.name} — {e.power_w:.0f} W"
                        )
                    )

        def remove_one():
            sel = self.sim_selected_tv.selection()
            if not sel:
                messagebox.showwarning("Aviso", "Selecione um equipamento para remover.")
                return
            for iid in sel:
                self.sim_selected_equipment = [x for x in self.sim_selected_equipment if x.name != iid]
                if iid in self.sim_usage:
                    del self.sim_usage[iid]
                self.sim_selected_tv.delete(iid)

        ttk.Button(mid, text="Adicionar →", width=14, command=add_one).pack(padx=4, pady=4)
        ttk.Button(mid, text="← Remover", width=14, command=remove_one).pack(padx=4, pady=4)

        # NAV BOTTOM
        nav = ttk.Frame(self.sim_frame)
        nav.pack(fill="x", pady=12, padx=8)

        ttk.Button(nav, text="Voltar", command=self._sim_step1).pack(side="left")

        def go_next():
            if not self.sim_selected_equipment:
                messagebox.showwarning("Aviso", "Adicione ao menos um equipamento.")
                return
            self._sim_step3()

        ttk.Button(nav, text="Próximo →", command=go_next).pack(side="right")


    # ----------------- STEP 3: configurar horas/dias (popup por equipamento) -----------------
    def _sim_step3(self):
        self._sim_clear_frame()
        ttk.Label(self.sim_frame, text="Simulação — Passo 3/4: Informar Tempo de Uso",
                  font=("Segoe UI", 16, "bold")).pack(pady=(6,12))

        list_frame = ttk.Frame(self.sim_frame); list_frame.pack(fill="both", expand=True, padx=8, pady=6)
        self.sim_config_list = ttk.Treeview(list_frame, columns=("power","hours","days","status"), show="headings", height=12)
        self.sim_config_list.heading("power", text="Pot (W)")
        self.sim_config_list.heading("hours", text="Horas/dia")
        self.sim_config_list.heading("days", text="Dias/mês")
        self.sim_config_list.heading("status", text="Config.")
        self.sim_config_list.column("power", width=80, anchor="center")
        self.sim_config_list.column("hours", width=90, anchor="center")
        self.sim_config_list.column("days", width=90, anchor="center")
        self.sim_config_list.column("status", width=90, anchor="center")
        self.sim_config_list.pack(fill="both", expand=True)

        # populate
        for e in self.sim_selected_equipment:
            hours, days = self.sim_usage.get(e.name, (0,0))
            status = "OK" if hours>0 and days>0 else "—"
            self.sim_config_list.insert("", "end", iid=e.name, values=(f"{e.power_w:.0f}", str(hours), str(days), status))

        # actions
        def cfg_selected():
            sel = self.sim_config_list.selection()
            if not sel:
                messagebox.showwarning("Aviso", "Selecione um equipamento para configurar.")
                return
            iid = sel[0]
            e = next((x for x in self.sim_selected_equipment if x.name == iid), None)
            if not e: return
            self._sim_config_popup(e)

        ttk.Button(self.sim_frame, text="Configurar Selecionado", command=cfg_selected).pack(pady=8)

        # bottom nav
        nav = ttk.Frame(self.sim_frame); nav.pack(fill="x", pady=12, padx=8)
        ttk.Button(nav, text="Voltar", command=self._sim_step2).pack(side="left")
        def go_next():
            # check that all configured
            for e in self.sim_selected_equipment:
                h,d = self.sim_usage.get(e.name, (0,0))
                if h <= 0 or d <= 0:
                    messagebox.showwarning("Aviso", f"Configure horas e dias para '{e.name}' antes de continuar.")
                    return
            self._sim_step4()
        ttk.Button(nav, text="Próximo →", command=go_next).pack(side="right")

    def _sim_config_popup(self, equipment):
        win = tk.Toplevel(self); win.title(f"Configurar uso — {equipment.name}"); 
        win.geometry("440x320"); 
        win.grab_set()
        ttk.Label(win, text=equipment.name, font=("Segoe UI", 11, "bold")).pack(pady=8)
        ttk.Label(win, text=f"Potência: {equipment.power_w:.0f} W").pack(pady=4)

        ttk.Label(win, text="Horas por dia:").pack(pady=(8,0))
        ent_h = ttk.Entry(win); ent_h.pack(fill="x", padx=20)

        ttk.Label(win, text="Dias por mês:").pack(pady=(8,0))
        ent_d = ttk.Entry(win); ent_d.pack(fill="x", padx=20)

        # preload if present
        if equipment.name in self.sim_usage:
            h,d = self.sim_usage[equipment.name]
            ent_h.insert(0, str(h)); ent_d.insert(0, str(d))

        def salvar():
            try:
                h = float(ent_h.get())
                d = float(ent_d.get())
                if h < 0 or d < 0:
                    raise Exception("Valores devem ser positivos.")
                self.sim_usage[equipment.name] = (h,d)
                win.destroy()
                # refresh list in step3
                if getattr(self, "sim_config_list", None):
                    for iid in self.sim_config_list.get_children():
                        vals = self.sim_config_list.item(iid, "values")
                        if iid == equipment.name:
                            status = "OK" if h>0 and d>0 else "—"
                            self.sim_config_list.item(iid, values=(f"{equipment.power_w:.0f}", str(h), str(d), status))
            except Exception as ex:
                messagebox.showerror("Erro", str(ex))

        btns = ttk.Frame(win)
        btns.pack(pady=12)
        ttk.Button( btns, text="Cancelar", command=win.destroy, width=12 ).pack(side="left", padx=8)
        ttk.Button( btns, text="Salvar", command=salvar, width=12 ).pack(side="left", padx=8)

    # ----------------- STEP 4: Resultado -----------------
    def _sim_step4(self):
        self._sim_clear_frame()
        ttk.Label(self.sim_frame, text="Simulação — Passo 4/4: Resultado",
                  font=("Segoe UI", 16, "bold")).pack(pady=(6,12))

        # result table (compact)
        cols = ("equip","kw","hours","days","cons_kwh","cost")
        tv = ttk.Treeview(self.sim_frame, columns=cols, show="headings", height=12)
        tv.heading("equip", text="Equipamento"); tv.column("equip", width=200, anchor="w")
        tv.heading("kw", text="kW"); tv.column("kw", width=60, anchor="center")
        tv.heading("hours", text="h/d"); tv.column("hours", width=50, anchor="center")
        tv.heading("days", text="d/m"); tv.column("days", width=50, anchor="center")
        tv.heading("cons_kwh", text="kWh/mês"); tv.column("cons_kwh", width=90, anchor="center")
        tv.heading("cost", text="Custo (R$)"); tv.column("cost", width=90, anchor="center")
        tv.pack(fill="both", expand=True, padx=8, pady=6)

        total_kwh = 0.0
        total_cost = 0.0
        tarif = float(self.sim_residence_tariff or 0.0)

        for e in self.sim_selected_equipment:
            h,d = self.sim_usage.get(e.name, (0,0))
            kw = e.power_w / 1000.0
            cons = kw * h * d
            cost = cons * tarif
            tv.insert("", "end", values=(e.name, f"{kw:.3f}", f"{h:.1f}", f"{d:.0f}", f"{cons:.3f}", f"{cost:.2f}"))
            total_kwh += cons
            total_cost += cost

        summary = ttk.Frame(self.sim_frame); summary.pack(fill="x", padx=8, pady=8)
        ttk.Label(summary, text=f"Consumo total: {total_kwh:.3f} kWh/mês").pack(anchor="w")
        ttk.Label(summary, text=f"Custo total: R$ {total_cost:.2f} (Tarifa: R$ {tarif:.4f}/kWh)").pack(anchor="w")

        # nav
        nav = ttk.Frame(self.sim_frame); nav.pack(fill="x", pady=12, padx=8)
        ttk.Button(nav, text="Voltar", command=self._sim_step3).pack(side="left")
        def finalizar():
            messagebox.showinfo("Concluído", "Simulação concluída. Voltando para Home.")
            self._build_home()
        ttk.Button(nav, text="Concluir", command=finalizar).pack(side="right")

    def _abrir_sobre(self):
        for w in self.winfo_children():
            w.destroy()

        frame = ttk.Frame(self)
        frame.pack(fill="both", expand=True, padx=30, pady=30)

        ttk.Label(
            frame,
            text="Sobre o Projeto — Metodologia RAD",
            font=("Segoe UI", 24, "bold"),
            anchor="center"
        ).pack(pady=(0, 30))

        texto = (
            "Este sistema foi desenvolvido utilizando a metodologia RAD\n"
            "(Rapid Application Development — Desenvolvimento Rápido de Aplicações).\n\n"
            "O RAD é baseado em quatro pilares principais:\n\n"
            "1. **Planejamento Rápido**:\n"
            "   Definição inicial simples e direta do escopo, objetivos e funcionalidades.\n\n"
            "2. **Prototipagem Contínua**:\n"
            "   Interface e funcionalidades vão sendo criadas, testadas e aprimoradas\n"
            "   de forma iterativa com o usuário.\n\n"
            "3. **Construção Incremental**:\n"
            "   O sistema é construído em módulos pequenos, permitindo ajustes rápidos.\n\n"
            "4. **Feedback Frequente**:\n"
            "   O usuário participa constantemente, garantindo que o resultado final\n"
            "   seja exatamente o esperado.\n\n"
            "Este projeto foi evoluindo passo a passo baseado no seu feedback,\n"
            "seguindo fielmente a filosofia RAD: rápido, iterativo e orientado ao usuário.\n"
        )

        lbl = tk.Text(
            frame,
            height=18,
            bg=BG,
            fg=TEXT_FG,
            font=("Segoe UI", 12),
            relief="flat",
            wrap="word"
        )
        lbl.insert("1.0", texto)
        lbl.config(state="disabled")
        lbl.pack(fill="both", expand=True, pady=(0, 20))

        ttk.Button(
            frame,
            text="Voltar",
            width=20,
            command=self._build_home
        ).pack(pady=10)


    def _show_placeholder(self, txt):
        for w in self.winfo_children(): w.destroy()
        f = ttk.Frame(self); f.pack(expand=True)
        ttk.Label(f, text=txt, font=('Segoe UI', 22, 'bold')).pack(pady=20)
        ttk.Button(f, text='Voltar', command=self._build_home).pack(pady=10)

if __name__ == '__main__':
    App().mainloop()
