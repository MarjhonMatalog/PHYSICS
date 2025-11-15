import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
from Physics_calculations import PhysicsBackend


class PhysicsCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Physics Calculator + Visualizer")
        self.root.geometry("1200x800")

        # Initialize backend
        self.backend = PhysicsBackend()

        # Initialize figure tracking
        self.current_figures = []
        self.current_canvases = []

        # Set theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        # Create simple solid background
        self.main_frame = ctk.CTkFrame(root, fg_color=("#2b2b2b", "#2b2b2b"))
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Create sidebar and main content
        self.create_sidebar()
        self.create_main_content()

        # Initialize current module
        self.current_module = "Kinematics"
        self.show_kinematics_calculator()

    def create_sidebar(self):
        """Create sidebar with module selection"""
        sidebar_frame = ctk.CTkFrame(self.main_frame, width=180, corner_radius=10,
                                     fg_color=("#3d3d3d", "#3d3d3d"))
        sidebar_frame.pack(side="left", fill="y", padx=(0, 10), pady=10)
        sidebar_frame.pack_propagate(False)

        title_label = ctk.CTkLabel(sidebar_frame, text="Physics Modules",
                                   font=ctk.CTkFont(size=18, weight="bold"),
                                   text_color="white")
        title_label.pack(pady=20)

        modules = ["Kinematics", "Newton's Law", "PE & KE", "Momentum"]
        self.module_buttons = []

        for module in modules:
            btn = ctk.CTkButton(sidebar_frame, text=module,
                                command=lambda m=module: self.switch_module(m),
                                font=ctk.CTkFont(size=14),
                                height=40,
                                corner_radius=8,
                                fg_color=("#4CAF50", "#45a049"),
                                hover_color=("#388E3C", "#357a38"),
                                text_color="white")
            btn.pack(pady=8, padx=15, fill="x")
            self.module_buttons.append(btn)

    def create_main_content(self):
        """Create main content area"""
        self.content_frame = ctk.CTkFrame(self.main_frame, corner_radius=10,
                                          fg_color=("#3d3d3d", "#3d3d3d"))
        self.content_frame.pack(side="right", fill="both", expand=True, padx=(0, 0), pady=10)

        # Main title
        self.module_title = ctk.CTkLabel(self.content_frame, text="",
                                         font=ctk.CTkFont(size=22, weight="bold"),
                                         text_color="white")
        self.module_title.pack(pady=15)

        # Notebook for Calculator and Visualization tabs
        self.notebook = ttk.Notebook(self.content_frame)
        self.notebook.pack(fill="both", expand=True, padx=15, pady=10)

        # Calculator tab
        self.calc_frame = ctk.CTkFrame(self.notebook, fg_color=("#2b2b2b", "#2b2b2b"))
        self.notebook.add(self.calc_frame, text="🧮 Calculator")

        # Visualization tab
        self.viz_frame = ctk.CTkFrame(self.notebook, fg_color=("#2b2b2b", "#2b2b2b"))
        self.notebook.add(self.viz_frame, text="📊 Visualization")

        # Add placeholder for visualization
        self.create_visualization_placeholder()

    def create_visualization_placeholder(self):
        """Create placeholder for visualization tab"""
        placeholder = ctk.CTkFrame(self.viz_frame, fg_color="transparent")
        placeholder.pack(fill="both", expand=True, padx=20, pady=20)

        label = ctk.CTkLabel(placeholder,
                             text="Visualization Area\n\nPerform calculations to see graphs and diagrams",
                             font=ctk.CTkFont(size=16),
                             text_color="lightgray",
                             justify="center")
        label.pack(expand=True)

    def clear_visualizations(self):
        """Clear all figures and canvases"""
        # Check if attributes exist before trying to use them
        if hasattr(self, 'current_canvases'):
            for canvas in self.current_canvases:
                try:
                    canvas.get_tk_widget().destroy()
                except:
                    pass

        if hasattr(self, 'current_figures'):
            for fig in self.current_figures:
                try:
                    plt.close(fig)
                except:
                    pass

        # Reinitialize the lists
        self.current_figures = []
        self.current_canvases = []

        # Clear visualization frame
        for widget in self.viz_frame.winfo_children():
            widget.destroy()

    def switch_module(self, module):
        """Switch between physics modules"""
        self.current_module = module
        self.module_title.configure(text=f"{module} Calculator")

        # Clear previous content
        for widget in self.calc_frame.winfo_children():
            widget.destroy()

        self.clear_visualizations()
        self.create_visualization_placeholder()

        if module == "Kinematics":
            self.show_kinematics_calculator()
        elif module == "Newton's Law":
            self.show_newtons_law_calculator()
        elif module == "PE & KE":
            self.show_energy_calculator()
        elif module == "Momentum":
            self.show_momentum_calculator()

    # ========== KINEMATICS CALCULATOR ==========
    def show_kinematics_calculator(self):
        """Kinematics calculator"""
        main_container = ctk.CTkFrame(self.calc_frame, fg_color=("#3d3d3d", "#3d3d3d"))
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Instructions
        ctk.CTkLabel(main_container,
                     text="Enter known values (leave unknown fields empty):",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color="lightblue").pack(pady=(0, 20))

        # Input container
        input_container = ctk.CTkFrame(main_container, fg_color="transparent")
        input_container.pack(fill="both", expand=True)

        # Create input fields
        self.kinematics_entries = {}

        # Row 1
        row1 = ctk.CTkFrame(input_container, fg_color="transparent")
        row1.pack(fill="x", pady=5)
        self.kinematics_entries['u'] = self.create_input_field_row(row1, "Initial Velocity (u) m/s:", 0)
        self.kinematics_entries['v'] = self.create_input_field_row(row1, "Final Velocity (v) m/s:", 1)

        # Row 2
        row2 = ctk.CTkFrame(input_container, fg_color="transparent")
        row2.pack(fill="x", pady=5)
        self.kinematics_entries['a'] = self.create_input_field_row(row2, "Acceleration (a) m/s²:", 0)
        self.kinematics_entries['t'] = self.create_input_field_row(row2, "Time (t) s:", 1)

        # Row 3
        row3 = ctk.CTkFrame(input_container, fg_color="transparent")
        row3.pack(fill="x", pady=5)
        self.kinematics_entries['s'] = self.create_input_field_row(row3, "Displacement (s) m:", 0)

        # Calculate button
        button_frame = ctk.CTkFrame(main_container, fg_color="transparent")
        button_frame.pack(fill="x", pady=30)

        ctk.CTkButton(button_frame,
                      text="🚀 Calculate Kinematics",
                      command=self.calculate_kinematics,
                      font=ctk.CTkFont(size=16, weight="bold"),
                      height=45,
                      corner_radius=10,
                      fg_color=("#2196F3", "#1976D2"),
                      hover_color=("#1976D2", "#1565C0")).pack(pady=10)

        # Results area
        results_frame = ctk.CTkFrame(main_container,
                                     fg_color=("#2b2b2b", "#2b2b2b"),
                                     corner_radius=10,
                                     border_width=2,
                                     border_color=("#4CAF50", "#45a049"))
        results_frame.pack(fill="x", pady=10)

        self.kinematics_results = ctk.CTkLabel(results_frame,
                                               text="Enter values and click calculate to see results...",
                                               font=ctk.CTkFont(size=14),
                                               text_color="lightgray",
                                               justify="left")
        self.kinematics_results.pack(pady=15, padx=15)

    def calculate_kinematics(self):
        """Calculate kinematics using backend"""
        try:
            # Get values from entries
            u = self.get_float_value(self.kinematics_entries['u'])
            v = self.get_float_value(self.kinematics_entries['v'])
            a = self.get_float_value(self.kinematics_entries['a'])
            t = self.get_float_value(self.kinematics_entries['t'])
            s = self.get_float_value(self.kinematics_entries['s'])

            # Call backend
            results = self.backend.calculate_kinematics(u=u, v=v, a=a, t=t, s=s)

            if 'error' in results:
                self.kinematics_results.configure(text=f"❌ Error: {results['error']}",
                                                  text_color="#ff6b6b")
            else:
                result_text = "📊 Kinematics Results:\n\n"
                for key, value in results.items():
                    formatted_key = key.replace('_', ' ').title()
                    result_text += f"• {formatted_key}: {value:.4f}\n"
                self.kinematics_results.configure(text=result_text,
                                                  text_color="#4CAF50")

                # Update visualization
                self.update_kinematics_visualization(results)

        except Exception as e:
            self.kinematics_results.configure(text=f"❌ Calculation error: {str(e)}",
                                              text_color="#ff6b6b")

    # ========== NEWTON'S LAW CALCULATOR ==========
    def show_newtons_law_calculator(self):
        """Newton's Law calculator"""
        main_container = ctk.CTkFrame(self.calc_frame, fg_color=("#3d3d3d", "#3d3d3d"))
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(main_container,
                     text="Enter any two values to calculate the third:",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color="lightblue").pack(pady=(0, 20))

        input_container = ctk.CTkFrame(main_container, fg_color="transparent")
        input_container.pack(fill="both", expand=True)

        # Input fields
        self.newton_entries = {}

        # Row 1
        row1 = ctk.CTkFrame(input_container, fg_color="transparent")
        row1.pack(fill="x", pady=5)
        self.newton_entries['force'] = self.create_input_field_row(row1, "Force (F) N:", 0)
        self.newton_entries['mass'] = self.create_input_field_row(row1, "Mass (m) kg:", 1)

        # Row 2
        row2 = ctk.CTkFrame(input_container, fg_color="transparent")
        row2.pack(fill="x", pady=5)
        self.newton_entries['acceleration'] = self.create_input_field_row(row2, "Acceleration (a) m/s²:", 0)

        # Calculate button
        button_frame = ctk.CTkFrame(main_container, fg_color="transparent")
        button_frame.pack(fill="x", pady=30)

        ctk.CTkButton(button_frame,
                      text="💪 Calculate Newton's Law",
                      command=self.calculate_newtons_law,
                      font=ctk.CTkFont(size=16, weight="bold"),
                      height=45,
                      corner_radius=10,
                      fg_color=("#2196F3", "#1976D2"),
                      hover_color=("#1976D2", "#1565C0")).pack(pady=10)

        # Results area
        results_frame = ctk.CTkFrame(main_container,
                                     fg_color=("#2b2b2b", "#2b2b2b"),
                                     corner_radius=10,
                                     border_width=2,
                                     border_color=("#4CAF50", "#45a049"))
        results_frame.pack(fill="x", pady=10)

        self.newton_results = ctk.CTkLabel(results_frame,
                                           text="Enter values and click calculate to see results...",
                                           font=ctk.CTkFont(size=14),
                                           text_color="lightgray",
                                           justify="left")
        self.newton_results.pack(pady=15, padx=15)

    def calculate_newtons_law(self):
        """Calculate Newton's Law using backend"""
        try:
            force = self.get_float_value(self.newton_entries['force'])
            mass = self.get_float_value(self.newton_entries['mass'])
            acceleration = self.get_float_value(self.newton_entries['acceleration'])

            results = self.backend.calculate_newtons_law(force=force, mass=mass, acceleration=acceleration)

            if 'error' in results:
                self.newton_results.configure(text=f"❌ Error: {results['error']}",
                                              text_color="#ff6b6b")
            else:
                result_text = "📊 Newton's Law Results:\n\n"
                for key, value in results.items():
                    formatted_key = key.replace('_', ' ').title()
                    result_text += f"• {formatted_key}: {value:.4f}\n"
                self.newton_results.configure(text=result_text,
                                              text_color="#4CAF50")
                self.update_newtons_law_visualization(results)

        except Exception as e:
            self.newton_results.configure(text=f"❌ Calculation error: {str(e)}",
                                          text_color="#ff6b6b")

    # ========== ENERGY CALCULATOR ==========
    def show_energy_calculator(self):
        """Energy calculator"""
        main_container = ctk.CTkFrame(self.calc_frame, fg_color=("#3d3d3d", "#3d3d3d"))
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(main_container,
                     text="Enter known values to calculate energies:",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color="lightblue").pack(pady=(0, 20))

        input_container = ctk.CTkFrame(main_container, fg_color="transparent")
        input_container.pack(fill="both", expand=True)

        # Input fields
        self.energy_entries = {}

        # Row 1
        row1 = ctk.CTkFrame(input_container, fg_color="transparent")
        row1.pack(fill="x", pady=5)
        self.energy_entries['mass'] = self.create_input_field_row(row1, "Mass (m) kg:", 0)
        self.energy_entries['velocity'] = self.create_input_field_row(row1, "Velocity (v) m/s:", 1)

        # Row 2
        row2 = ctk.CTkFrame(input_container, fg_color="transparent")
        row2.pack(fill="x", pady=5)
        self.energy_entries['height'] = self.create_input_field_row(row2, "Height (h) m:", 0)
        self.energy_entries['ke'] = self.create_input_field_row(row2, "Kinetic Energy (KE) J:", 1)

        # Row 3
        row3 = ctk.CTkFrame(input_container, fg_color="transparent")
        row3.pack(fill="x", pady=5)
        self.energy_entries['pe'] = self.create_input_field_row(row3, "Potential Energy (PE) J:", 0)

        # Calculate button
        button_frame = ctk.CTkFrame(main_container, fg_color="transparent")
        button_frame.pack(fill="x", pady=30)

        ctk.CTkButton(button_frame,
                      text="⚡ Calculate Energy",
                      command=self.calculate_energy,
                      font=ctk.CTkFont(size=16, weight="bold"),
                      height=45,
                      corner_radius=10,
                      fg_color=("#2196F3", "#1976D2"),
                      hover_color=("#1976D2", "#1565C0")).pack(pady=10)

        # Results area
        results_frame = ctk.CTkFrame(main_container,
                                     fg_color=("#2b2b2b", "#2b2b2b"),
                                     corner_radius=10,
                                     border_width=2,
                                     border_color=("#4CAF50", "#45a049"))
        results_frame.pack(fill="x", pady=10)

        self.energy_results = ctk.CTkLabel(results_frame,
                                           text="Enter values and click calculate to see results...",
                                           font=ctk.CTkFont(size=14),
                                           text_color="lightgray",
                                           justify="left")
        self.energy_results.pack(pady=15, padx=15)

    def calculate_energy(self):
        """Calculate energy using backend"""
        try:
            mass = self.get_float_value(self.energy_entries['mass'])
            velocity = self.get_float_value(self.energy_entries['velocity'])
            height = self.get_float_value(self.energy_entries['height'])
            ke = self.get_float_value(self.energy_entries['ke'])
            pe = self.get_float_value(self.energy_entries['pe'])

            results = self.backend.calculate_energy(mass=mass, velocity=velocity, height=height, ke=ke, pe=pe)

            if 'error' in results:
                self.energy_results.configure(text=f"❌ Error: {results['error']}",
                                              text_color="#ff6b6b")
            else:
                result_text = "📊 Energy Results:\n\n"
                for key, value in results.items():
                    formatted_key = key.replace('_', ' ').title()
                    result_text += f"• {formatted_key}: {value:.4f}\n"
                self.energy_results.configure(text=result_text,
                                              text_color="#4CAF50")
                self.update_energy_visualization(results)

        except Exception as e:
            self.energy_results.configure(text=f"❌ Calculation error: {str(e)}",
                                          text_color="#ff6b6b")

    # ========== MOMENTUM CALCULATOR ==========
    def show_momentum_calculator(self):
        """Momentum calculator"""
        main_container = ctk.CTkFrame(self.calc_frame, fg_color=("#3d3d3d", "#3d3d3d"))
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(main_container,
                     text="Enter values for two objects:",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color="lightblue").pack(pady=(0, 20))

        input_container = ctk.CTkFrame(main_container, fg_color="transparent")
        input_container.pack(fill="both", expand=True)

        # Input fields
        self.momentum_entries = {}

        # Object 1 section
        ctk.CTkLabel(input_container,
                     text="Object 1:",
                     font=ctk.CTkFont(size=14, weight="bold"),
                     text_color="lightgreen").pack(anchor="w", pady=(10, 5))

        row1 = ctk.CTkFrame(input_container, fg_color="transparent")
        row1.pack(fill="x", pady=5)
        self.momentum_entries['mass1'] = self.create_input_field_row(row1, "Mass 1 (kg):", 0)
        self.momentum_entries['velocity1'] = self.create_input_field_row(row1, "Velocity 1 (m/s):", 1)

        # Object 2 section
        ctk.CTkLabel(input_container,
                     text="Object 2:",
                     font=ctk.CTkFont(size=14, weight="bold"),
                     text_color="lightgreen").pack(anchor="w", pady=(20, 5))

        row2 = ctk.CTkFrame(input_container, fg_color="transparent")
        row2.pack(fill="x", pady=5)
        self.momentum_entries['mass2'] = self.create_input_field_row(row2, "Mass 2 (kg):", 0)
        self.momentum_entries['velocity2'] = self.create_input_field_row(row2, "Velocity 2 (m/s):", 1)

        # Calculate button
        button_frame = ctk.CTkFrame(main_container, fg_color="transparent")
        button_frame.pack(fill="x", pady=30)

        ctk.CTkButton(button_frame,
                      text="🎯 Calculate Momentum",
                      command=self.calculate_momentum,
                      font=ctk.CTkFont(size=16, weight="bold"),
                      height=45,
                      corner_radius=10,
                      fg_color=("#2196F3", "#1976D2"),
                      hover_color=("#1976D2", "#1565C0")).pack(pady=10)

        # Results area
        results_frame = ctk.CTkFrame(main_container,
                                     fg_color=("#2b2b2b", "#2b2b2b"),
                                     corner_radius=10,
                                     border_width=2,
                                     border_color=("#4CAF50", "#45a049"))
        results_frame.pack(fill="x", pady=10)

        self.momentum_results = ctk.CTkLabel(results_frame,
                                             text="Enter values and click calculate to see results...",
                                             font=ctk.CTkFont(size=14),
                                             text_color="lightgray",
                                             justify="left")
        self.momentum_results.pack(pady=15, padx=15)

    def calculate_momentum(self):
        """Calculate momentum using backend"""
        try:
            mass1 = self.get_float_value(self.momentum_entries['mass1'])
            velocity1 = self.get_float_value(self.momentum_entries['velocity1'])
            mass2 = self.get_float_value(self.momentum_entries['mass2'])
            velocity2 = self.get_float_value(self.momentum_entries['velocity2'])

            results = self.backend.calculate_momentum(mass1=mass1, velocity1=velocity1,
                                                      mass2=mass2, velocity2=velocity2)

            if 'error' in results:
                self.momentum_results.configure(text=f"❌ Error: {results['error']}",
                                                text_color="#ff6b6b")
            else:
                result_text = "📊 Momentum Results:\n\n"
                for key, value in results.items():
                    formatted_key = key.replace('_', ' ').title()
                    result_text += f"• {formatted_key}: {value:.4f}\n"
                self.momentum_results.configure(text=result_text,
                                                text_color="#4CAF50")
                self.update_momentum_visualization(results)

        except Exception as e:
            self.momentum_results.configure(text=f"❌ Calculation error: {str(e)}",
                                            text_color="#ff6b6b")

    # ========== HELPER METHODS ==========
    def create_input_field_row(self, parent, label, position):
        """Create input field in a row"""
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(side="left", fill="x", expand=True, padx=5)

        ctk.CTkLabel(frame,
                     text=label,
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color="white").pack(anchor="w", pady=(0, 5))

        entry = ctk.CTkEntry(frame,
                             font=ctk.CTkFont(size=12),
                             height=35,
                             corner_radius=8,
                             fg_color=("#1e1e1e", "#1e1e1e"),
                             text_color="white",
                             border_color=("#4CAF50", "#45a049"),
                             border_width=1)
        entry.pack(fill="x")

        return entry

    def get_float_value(self, entry):
        """Get float value from entry, return None if empty"""
        value = entry.get().strip()
        return float(value) if value else None

    # ========== VISUALIZATION METHODS ==========
    def update_kinematics_visualization(self, results):
        """Update kinematics visualization"""
        self.clear_visualizations()

        # Create visualization container
        viz_container = ctk.CTkFrame(self.viz_frame, fg_color="transparent")
        viz_container.pack(fill="both", expand=True, padx=10, pady=10)

        # Create figure for kinematics
        fig, axes = plt.subplots(2, 2, figsize=(12, 8))
        fig.suptitle('Kinematics Visualization', fontsize=16, fontweight='bold')

        # Extract values for visualization
        u = self.get_float_value(self.kinematics_entries['u']) or 0
        a = self.get_float_value(self.kinematics_entries['a']) or 0
        t = self.get_float_value(self.kinematics_entries['t']) or 1

        time_points = np.linspace(0, max(t, 5), 100)

        # Velocity vs Time
        velocities = u + a * time_points
        axes[0, 0].plot(time_points, velocities, 'b-', linewidth=2)
        axes[0, 0].set_title('Velocity vs Time')
        axes[0, 0].set_xlabel('Time (s)')
        axes[0, 0].set_ylabel('Velocity (m/s)')
        axes[0, 0].grid(True, alpha=0.3)

        # Distance vs Time
        distances = u * time_points + 0.5 * a * time_points ** 2
        axes[0, 1].plot(time_points, distances, 'r-', linewidth=2)
        axes[0, 1].set_title('Distance vs Time')
        axes[0, 1].set_xlabel('Time (s)')
        axes[0, 1].set_ylabel('Distance (m)')
        axes[0, 1].grid(True, alpha=0.3)

        # Acceleration vs Time
        accelerations = np.full_like(time_points, a)
        axes[1, 0].plot(time_points, accelerations, 'g-', linewidth=2)
        axes[1, 0].set_title('Acceleration vs Time')
        axes[1, 0].set_xlabel('Time (s)')
        axes[1, 0].set_ylabel('Acceleration (m/s²)')
        axes[1, 0].grid(True, alpha=0.3)

        # Results summary
        axes[1, 1].axis('off')
        result_text = "Calculated Results:\n\n"
        for key, value in results.items():
            result_text += f"{key.replace('_', ' ').title()}: {value:.2f}\n"
        axes[1, 1].text(0.1, 0.9, result_text, transform=axes[1, 1].transAxes,
                        fontsize=10, verticalalignment='top')

        plt.tight_layout()

        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, viz_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

        self.current_figures.append(fig)
        self.current_canvases.append(canvas)

    def update_newtons_law_visualization(self, results):
        """Update Newton's law visualization"""
        self.clear_visualizations()

        viz_container = ctk.CTkFrame(self.viz_frame, fg_color="transparent")
        viz_container.pack(fill="both", expand=True, padx=10, pady=10)

        fig, axes = plt.subplots(1, 2, figsize=(12, 5))
        fig.suptitle("Newton's Second Law Visualization", fontsize=16, fontweight='bold')

        # Force diagram
        mass = self.get_float_value(self.newton_entries['mass']) or 1
        force = results.get('force', 0)
        acceleration = results.get('acceleration', 0)

        # Simple force diagram
        axes[0].arrow(0.5, 0.5, 0.3, 0, head_width=0.1, head_length=0.1, fc='red', ec='red', linewidth=3)
        axes[0].text(0.7, 0.55, f'F = {force:.1f} N', fontsize=12, fontweight='bold')
        axes[0].add_patch(plt.Rectangle((0.4, 0.3), 0.2, 0.4, fill=True, color='blue', alpha=0.7))
        axes[0].text(0.5, 0.5, f'm = {mass} kg', ha='center', va='center', color='white', fontweight='bold')
        axes[0].set_xlim(0, 1)
        axes[0].set_ylim(0, 1)
        axes[0].set_title('Force Diagram')
        axes[0].set_aspect('equal')

        # Relationship graph
        masses = np.linspace(0.1, max(mass * 2, 1), 50)
        forces = masses * acceleration
        axes[1].plot(masses, forces, 'b-', linewidth=2)
        axes[1].set_xlabel('Mass (kg)')
        axes[1].set_ylabel('Force (N)')
        axes[1].set_title('F = m × a')
        axes[1].grid(True, alpha=0.3)

        plt.tight_layout()

        canvas = FigureCanvasTkAgg(fig, viz_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

        self.current_figures.append(fig)
        self.current_canvases.append(canvas)

    def update_energy_visualization(self, results):
        """Update energy visualization"""
        self.clear_visualizations()

        viz_container = ctk.CTkFrame(self.viz_frame, fg_color="transparent")
        viz_container.pack(fill="both", expand=True, padx=10, pady=10)

        fig, axes = plt.subplots(1, 2, figsize=(12, 5))
        fig.suptitle('Energy Visualization', fontsize=16, fontweight='bold')

        # Extract energy values
        ke = results.get('kinetic_energy', 0)
        pe = results.get('potential_energy', 0)
        total = results.get('total_energy', ke + pe)

        # Energy pie chart
        if total > 0:
            labels = ['Kinetic Energy', 'Potential Energy']
            sizes = [ke, pe]
            colors = ['#ff6b6b', '#4ecdc4']
            axes[0].pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
            axes[0].set_title('Energy Distribution')

        # Energy bar chart
        energy_types = ['Kinetic', 'Potential', 'Total']
        values = [ke, pe, total]
        colors = ['#ff6b6b', '#4ecdc4', '#45b7d1']
        bars = axes[1].bar(energy_types, values, color=colors, alpha=0.7)
        axes[1].set_ylabel('Energy (Joules)')
        axes[1].set_title('Energy Values')
        axes[1].grid(True, alpha=0.3)

        # Add value labels on bars
        for bar, value in zip(bars, values):
            if value > 0:
                axes[1].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + max(values) * 0.01,
                             f'{value:.1f} J', ha='center', va='bottom', fontweight='bold')

        plt.tight_layout()

        canvas = FigureCanvasTkAgg(fig, viz_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

        self.current_figures.append(fig)
        self.current_canvases.append(canvas)

    def update_momentum_visualization(self, results):
        """Update momentum visualization"""
        self.clear_visualizations()

        viz_container = ctk.CTkFrame(self.viz_frame, fg_color="transparent")
        viz_container.pack(fill="both", expand=True, padx=10, pady=10)

        fig, axes = plt.subplots(1, 2, figsize=(12, 5))
        fig.suptitle('Momentum Visualization', fontsize=16, fontweight='bold')

        # Extract momentum values
        p1 = results.get('momentum1', 0)
        p2 = results.get('momentum2', 0)
        total_p = results.get('total_momentum', p1 + p2)

        # Momentum bar chart
        colors = ['#45b7d1', '#ff6b6b', '#96ceb4']
        bars = axes[0].barh(['Object 1', 'Object 2', 'Total'], [p1, p2, total_p], color=colors, alpha=0.7)
        axes[0].set_xlabel('Momentum (kg·m/s)')
        axes[0].set_title('Momentum Values')
        axes[0].grid(True, alpha=0.3)

        # Vector diagram
        scale = 0.1
        axes[1].quiver([0, 0], [0.3, 0.7], [p1 * scale, p2 * scale], [0, 0],
                       scale=1, scale_units='xy', angles='xy', color=['#45b7d1', '#ff6b6b'],
                       linewidth=3, alpha=0.7)
        axes[1].set_xlim(-max(abs(p1), abs(p2)) * scale * 1.2, max(abs(p1), abs(p2)) * scale * 1.2)
        axes[1].set_ylim(0, 1)
        axes[1].set_title('Momentum Vectors')
        axes[1].set_yticks([0.3, 0.7])
        axes[1].set_yticklabels(['Object 1', 'Object 2'], fontweight='bold')
        axes[1].grid(True, alpha=0.3)

        plt.tight_layout()

        canvas = FigureCanvasTkAgg(fig, viz_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

        self.current_figures.append(fig)
        self.current_canvases.append(canvas)


if __name__ == "__main__":
    root = ctk.CTk()
    app = PhysicsCalculator(root)
    root.mainloop()