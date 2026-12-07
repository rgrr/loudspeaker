#!/usr/bin/env python3
"""
Advanced Speaker Housing Optimizer with Visual Output
Interactive tool to design and visualize speaker enclosures
"""

import math
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch, Arc
import numpy as np
import os
from pathlib import Path

class SpeakerOptimizer:
    def __init__(self, fs, Qts, Vas, Xmax, Sd=150, Z_nom=8):
        """Initialize with driver parameters"""
        self.fs = fs
        self.Qts = Qts
        self.Vas = Vas
        self.Xmax = Xmax
        self.Sd = Sd
        self.Z_nom = Z_nom
        
        self.target_Qtc = 0.55  # Default target for ported
        self.box_type = "ported"  # "ported" or "sealed"
        self.box_volume = None
        self.box_width = None
        self.box_height = None
        self.box_depth = None
        self.port_diameter = 50  # mm
        self.port_length = None
        self.port_tune_freq = 50  # Hz
        
    def calculate_sealed_box(self):
        """Calculate sealed box parameters"""
        alpha = self.Qts**2 / (self.target_Qtc**2 - self.Qts**2)
        if alpha <= 0:
            return False
        self.box_volume = self.Vas / alpha
        self.fc = self.fs * math.sqrt(1 + alpha)
        return True
    
    def calculate_ported_box(self):
        """Calculate ported box parameters"""
        alpha = self.Qts**2 / (self.target_Qtc**2 - self.Qts**2)
        if alpha <= 0:
            return False
        self.box_volume = self.Vas / alpha
        self.fc = self.fs * math.sqrt(1 + alpha)
        self.calculate_port()
        return True
    
    def calculate_port(self):
        """Calculate port dimensions using Helmholtz formula"""
        # Port area in mm2
        A_port_mm2 = math.pi * (self.port_diameter/2)**2
        
        # Speed of sound in mm/s
        c = 343000
        
        # Volume in mm3
        V_mm3 = self.box_volume * 1e6
        
        # Port length: L = V * c^2 / (4 * pi^2 * Fb^2 * A)
        self.port_length = (V_mm3 * c**2) / (4 * math.pi**2 * self.port_tune_freq**2 * A_port_mm2)
    
    def calculate_dimensions(self, aspect_w=1.0, aspect_h=1.4, aspect_d=1.0):
        """Calculate box dimensions from volume"""
        usable_vol = self.box_volume * 0.85 if self.box_type == "ported" else self.box_volume * 0.85
        
        # Calculate based on aspect ratios
        height_m = (usable_vol / (aspect_w * aspect_h * aspect_d)) ** (1.0/3.0)
        self.box_width = height_m * aspect_w * 1000  # Convert to mm
        self.box_height = height_m * aspect_h * 1000
        self.box_depth = height_m * aspect_d * 1000
    
    def get_sensitivity(self):
        """Calculate speaker sensitivity"""
        return 85 + 20 * math.log10(self.Sd)
    
    def get_crossover_values(self):
        """Calculate crossover component values"""
        crossover_freq = self.fc * 2.5
        L_low = self.Z_nom / (2 * math.pi * crossover_freq)
        C_high = 1 / (2 * math.pi * self.Z_nom * crossover_freq)
        return crossover_freq, L_low * 1000, C_high * 1e6
    
    def print_summary(self):
        """Print optimization summary"""
        print("\n" + "="*70)
        print("SPEAKER HOUSING OPTIMIZATION SUMMARY")
        print("="*70)
        print(f"\nDriver Specifications:")
        print(f"  fs: {self.fs} Hz, Qts: {self.Qts}, Vas: {self.Vas}L, Xmax: {self.Xmax}mm")
        
        print(f"\n{self.box_type.upper()} BOX DESIGN:")
        print(f"  Volume: {self.box_volume:.1f} liters")
        print(f"  Dimensions: {self.box_width:.0f} × {self.box_height:.0f} × {self.box_depth:.0f} mm")
        print(f"  Qtc: {self.target_Qtc:.3f}")
        print(f"  Bass (-3dB): ~{self.fc:.0f} Hz")
        
        if self.box_type == "ported":
            print(f"\nPORT DESIGN:")
            print(f"  Tuning Frequency: {self.port_tune_freq} Hz")
            print(f"  Diameter: {self.port_diameter} mm")
            print(f"  Length: {self.port_length:.0f} mm")
        
        crossover_freq, L_low, C_high = self.get_crossover_values()
        print(f"\nCROSSOVER:")
        print(f"  Frequency: {crossover_freq:.0f} Hz")
        print(f"  Inductor: {L_low:.1f} mH")
        print(f"  Capacitor: {C_high:.0f} uF")
        
        print(f"\nSensitivity: {self.get_sensitivity():.1f} dB @ 1W/1m")
        print("="*70 + "\n")

class EnclosureDrawer:
    """Create visual drawings of speaker enclosure"""
    
    def __init__(self, optimizer):
        self.opt = optimizer
        self.output_dir = Path("drawings")
        self.output_dir.mkdir(exist_ok=True)
    
    def draw_front_view(self, filename="front_view.png"):
        """Draw front view of enclosure with driver mount"""
        fig, ax = plt.subplots(figsize=(12, 14), dpi=100)
        
        W = self.opt.box_width / 10  # Convert mm to cm for drawing
        H = self.opt.box_height / 10
        
        # Draw enclosure box
        box = Rectangle((0, 0), W, H, linewidth=3, edgecolor='black', facecolor='wheat', alpha=0.3)
        ax.add_patch(box)
        
        # Draw driver (woofer)
        driver_diameter = 170  # mm typical 6-7 inch
        driver_radius = driver_diameter / 20  # Convert to cm
        driver_y = H * 0.65
        driver = Circle((W/2, driver_y), driver_radius, linewidth=2, edgecolor='darkblue', facecolor='lightblue', alpha=0.5)
        ax.add_patch(driver)
        
        # Draw tweeter
        tweeter_diameter = 25  # mm typical 1 inch tweeter
        tweeter_radius = tweeter_diameter / 20
        tweeter_x = W * 0.3
        tweeter_y = H * 0.8
        tweeter = Circle((tweeter_x, tweeter_y), tweeter_radius, linewidth=2, edgecolor='darkred', facecolor='lightcoral', alpha=0.5)
        ax.add_patch(tweeter)
        
        # Draw binding posts
        post_y = 2
        post1 = Rectangle((W*0.3-1, post_y), 1.5, 2, linewidth=1, edgecolor='gold', facecolor='gold')
        post2 = Rectangle((W*0.7-0.75, post_y), 1.5, 2, linewidth=1, edgecolor='gold', facecolor='gold')
        ax.add_patch(post1)
        ax.add_patch(post2)
        
        # Add dimensions
        ax.annotate('', xy=(0, H+1), xytext=(W, H+1), arrowprops=dict(arrowstyle='<->', color='red', lw=1.5))
        ax.text(W/2, H+1.5, f'{self.opt.box_width:.0f} mm', ha='center', fontsize=10, color='red', weight='bold')
        
        ax.annotate('', xy=(-1, 0), xytext=(-1, H), arrowprops=dict(arrowstyle='<->', color='red', lw=1.5))
        ax.text(-2.5, H/2, f'{self.opt.box_height:.0f} mm', ha='center', fontsize=10, color='red', weight='bold', rotation=90)
        
        # Labels
        ax.text(W/2, driver_y, 'Woofer\n170mm', ha='center', va='center', fontsize=9, weight='bold')
        ax.text(tweeter_x, tweeter_y+2, 'Tweeter\n25mm', ha='center', fontsize=8)
        ax.text(W*0.3, 0.5, 'L', ha='center', fontsize=9, weight='bold', color='gold')
        ax.text(W*0.7, 0.5, 'R', ha='center', fontsize=9, weight='bold', color='gold')
        
        ax.set_xlim(-4, W+2)
        ax.set_ylim(-2, H+3)
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_title('SPEAKER ENCLOSURE - FRONT VIEW', fontsize=14, weight='bold', pad=20)
        
        plt.tight_layout()
        filepath = self.output_dir / filename
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        print(f"Saved: {filepath}")
        plt.close()
    
    def draw_side_view(self, filename="side_view.png"):
        """Draw side view showing internal bracing and port"""
        fig, ax = plt.subplots(figsize=(12, 10), dpi=100)
        
        D = self.opt.box_depth / 10   # Depth in cm
        H = self.opt.box_height / 10  # Height in cm
        
        # Draw enclosure
        box = Rectangle((0, 0), D, H, linewidth=3, edgecolor='black', facecolor='wheat', alpha=0.3)
        ax.add_patch(box)
        
        # Draw internal bracing (horizontal)
        num_braces = 2
        brace_spacing = H / (num_braces + 1)
        for i in range(1, num_braces + 1):
            y = i * brace_spacing
            ax.plot([0, D], [y, y], 'b--', linewidth=1, alpha=0.5)
        
        # Draw damping material (shaded areas)
        damping_thickness = 0.5  # cm
        ax.fill_between([0, D], [damping_thickness, damping_thickness], [H, H], alpha=0.2, color='brown', label='Damping')
        ax.plot([damping_thickness, D-damping_thickness], [damping_thickness, damping_thickness], 'brown', linewidth=2)
        
        # Draw port if ported design
        if self.opt.box_type == "ported":
            port_x = D * 0.8
            port_y = H * 0.5
            port_radius = self.opt.port_diameter / 20  # Convert to cm
            port = Circle((port_x, port_y), port_radius, linewidth=2, edgecolor='darkred', facecolor='red', alpha=0.3)
            ax.add_patch(port)
            ax.text(port_x, port_y-2.5, f'Port\n{self.opt.port_diameter}mm dia\n{self.opt.port_length:.0f}mm L', 
                   ha='center', fontsize=9, weight='bold')
        
        # Dimensions
        ax.annotate('', xy=(0, H+1), xytext=(D, H+1), arrowprops=dict(arrowstyle='<->', color='red', lw=1.5))
        ax.text(D/2, H+1.5, f'{self.opt.box_depth:.0f} mm', ha='center', fontsize=10, color='red', weight='bold')
        
        ax.annotate('', xy=(-1, 0), xytext=(-1, H), arrowprops=dict(arrowstyle='<->', color='red', lw=1.5))
        ax.text(-2.5, H/2, f'{self.opt.box_height:.0f} mm', ha='center', fontsize=10, color='red', weight='bold', rotation=90)
        
        ax.set_xlim(-4, D+2)
        ax.set_ylim(-2, H+3)
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_title('SPEAKER ENCLOSURE - SIDE VIEW (Internal Structure)', fontsize=14, weight='bold', pad=20)
        ax.legend(loc='upper right')
        
        plt.tight_layout()
        filepath = self.output_dir / filename
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        print(f"Saved: {filepath}")
        plt.close()
    
    def draw_top_view(self, filename="top_view.png"):
        """Draw top view showing internal layout"""
        fig, ax = plt.subplots(figsize=(12, 10), dpi=100)
        
        W = self.opt.box_width / 10   # Width in cm
        D = self.opt.box_depth / 10   # Depth in cm
        
        # Draw enclosure
        box = Rectangle((0, 0), W, D, linewidth=3, edgecolor='black', facecolor='wheat', alpha=0.3)
        ax.add_patch(box)
        
        # Draw bracing grid
        braces_w = 2
        braces_d = 2
        
        for i in range(1, braces_w):
            x = (W / (braces_w)) * i
            ax.plot([x, x], [0, D], 'b--', linewidth=1, alpha=0.5)
        
        for i in range(1, braces_d):
            y = (D / (braces_d)) * i
            ax.plot([0, W], [y, y], 'b--', linewidth=1, alpha=0.5)
        
        # Indicate driver location
        driver_y = D * 0.3
        driver_x = W / 2
        driver_circle = Circle((driver_x, driver_y), 1, linewidth=1, edgecolor='blue', facecolor='lightblue', alpha=0.3)
        ax.add_patch(driver_circle)
        ax.text(driver_x, driver_y, 'Driver', ha='center', va='center', fontsize=8)
        
        # Indicate port location
        if self.opt.box_type == "ported":
            port_x = W * 0.9
            port_y = D * 0.5
            port_circle = Circle((port_x, port_y), 0.4, linewidth=1, edgecolor='red', facecolor='red', alpha=0.3)
            ax.add_patch(port_circle)
            ax.text(port_x, port_y-1, 'Port', ha='center', fontsize=8)
        
        # Dimensions
        ax.annotate('', xy=(0, D+0.5), xytext=(W, D+0.5), arrowprops=dict(arrowstyle='<->', color='red', lw=1.5))
        ax.text(W/2, D+1, f'{self.opt.box_width:.0f} mm', ha='center', fontsize=10, color='red', weight='bold')
        
        ax.annotate('', xy=(-0.5, 0), xytext=(-0.5, D), arrowprops=dict(arrowstyle='<->', color='red', lw=1.5))
        ax.text(-1.5, D/2, f'{self.opt.box_depth:.0f} mm', ha='center', fontsize=10, color='red', weight='bold', rotation=90)
        
        ax.set_xlim(-3, W+2)
        ax.set_ylim(-1, D+2)
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_title('SPEAKER ENCLOSURE - TOP VIEW', fontsize=14, weight='bold', pad=20)
        
        plt.tight_layout()
        filepath = self.output_dir / filename
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        print(f"Saved: {filepath}")
        plt.close()
    
    def draw_3d_perspective(self, filename="3d_perspective.png"):
        """Draw 3D perspective view of enclosure"""
        fig = plt.figure(figsize=(12, 10), dpi=100)
        ax = fig.add_subplot(111)
        
        W = self.opt.box_width / 10
        H = self.opt.box_height / 10
        D = self.opt.box_depth / 10
        
        # Draw 3D box (isometric-like projection)
        # Front face
        front = Rectangle((1, 1), W-2, H-2, linewidth=2, edgecolor='black', facecolor='wheat', alpha=0.5)
        ax.add_patch(front)
        
        # Top face (skewed)
        top_points = [(1, H), (1+D*0.3, H+D*0.2), (W-2+D*0.3, H+D*0.2), (W-2, H)]
        top = patches.Polygon(top_points, linewidth=2, edgecolor='black', facecolor='tan', alpha=0.4)
        ax.add_patch(top)
        
        # Right face (skewed)
        right_points = [(W-2, 1), (W-2+D*0.3, 1+D*0.2), (W-2+D*0.3, H+D*0.2), (W-2, H)]
        right = patches.Polygon(right_points, linewidth=2, edgecolor='black', facecolor='khaki', alpha=0.4)
        ax.add_patch(right)
        
        # Draw driver on front
        driver_radius = 170 / 20
        driver = Circle((W/2, H*0.65), driver_radius*0.7, linewidth=2, edgecolor='darkblue', facecolor='lightblue', alpha=0.7)
        ax.add_patch(driver)
        ax.text(W/2, H*0.65, 'Driver', ha='center', va='center', fontsize=10, weight='bold')
        
        # Port on rear face
        if self.opt.box_type == "ported":
            port_x = W - 2 + D*0.3*0.5
            port_y = H*0.5 + D*0.2*0.5
            port = Circle((port_x, port_y), 1.2, linewidth=2, edgecolor='darkred', facecolor='red', alpha=0.5)
            ax.add_patch(port)
        
        # Dimensions
        ax.text(W/2, 0.3, f'W: {self.opt.box_width:.0f} mm', ha='center', fontsize=10, weight='bold', color='red')
        ax.text(-0.5, H/2, f'H: {self.opt.box_height:.0f} mm', ha='center', fontsize=10, weight='bold', 
               color='red', rotation=90)
        ax.text(W-1+D*0.15, H+1.5, f'D: {self.opt.box_depth:.0f} mm', ha='center', fontsize=10, 
               weight='bold', color='red', rotation=20)
        
        ax.set_xlim(-2, W+D*0.3+2)
        ax.set_ylim(-0.5, H+D*0.2+2)
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_title('SPEAKER ENCLOSURE - 3D PERSPECTIVE VIEW', fontsize=14, weight='bold', pad=20)
        
        plt.tight_layout()
        filepath = self.output_dir / filename
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        print(f"Saved: {filepath}")
        plt.close()
    
    def draw_frequency_response(self, filename="frequency_response.png"):
        """Draw predicted frequency response curve"""
        fig, ax = plt.subplots(figsize=(12, 8), dpi=100)
        
        # Create frequency range
        freqs = np.logspace(1, 4.3, 500)  # 10 Hz to 20 kHz
        
        # Simple acoustic response model
        # Driver resonance peak
        Q = self.opt.Qts
        fs = self.opt.fs
        fc = self.opt.fc
        
        # Baffle step (presence peak)
        response = np.ones_like(freqs)
        
        # Sealed vs Ported response
        if self.opt.box_type == "ported":
            port_tune = self.opt.port_tune_freq
            # Ported box has boost at port tuning frequency
            for i, f in enumerate(freqs):
                # Resonance peak at port tuning
                if f < port_tune * 0.5:
                    response[i] = -24 * np.log10(f / fs)
                elif f < port_tune * 2:
                    response[i] = 10 * np.log10(1 / (1 + (f/port_tune - port_tune/f)**2))
                else:
                    response[i] = 24 * np.log10(port_tune / f)
        else:
            # Sealed box response
            for i, f in enumerate(freqs):
                response[i] = -12 * np.log10(1 + (f/fc)**4)
        
        # Normalize
        response = response - np.min(response) + 80
        
        ax.semilogx(freqs, response, 'b-', linewidth=2.5, label='Predicted Response')
        ax.axvline(self.opt.fc, color='red', linestyle='--', linewidth=1.5, label=f'Fc = {self.opt.fc:.0f} Hz')
        
        if self.opt.box_type == "ported":
            ax.axvline(self.opt.port_tune_freq, color='green', linestyle='--', linewidth=1.5, 
                       label=f'Port Tune = {self.opt.port_tune_freq:.0f} Hz')
        
        ax.grid(True, which='both', alpha=0.3)
        ax.set_xlabel('Frequency (Hz)', fontsize=12, weight='bold')
        ax.set_ylabel('SPL (dB)', fontsize=12, weight='bold')
        ax.set_title(f'{self.opt.box_type.upper()} BOX - Predicted Frequency Response', 
                    fontsize=14, weight='bold')
        ax.set_ylim([50, 120])
        ax.legend(fontsize=11, loc='lower left')
        
        plt.tight_layout()
        filepath = self.output_dir / filename
        plt.savefig(filepath, dpi=150, bbox_inches='tight')
        print(f"Saved: {filepath}")
        plt.close()
    
    def draw_all(self):
        """Generate all drawings"""
        print("\nGenerating enclosure drawings...")
        self.draw_front_view()
        self.draw_side_view()
        self.draw_top_view()
        self.draw_3d_perspective()
        self.draw_frequency_response()
        print(f"All drawings saved to: {self.output_dir.absolute()}\n")


def interactive_design():
    """Interactive design tool"""
    print("\n" + "="*70)
    print("FLEXIBLE SPEAKER HOUSING OPTIMIZER WITH VISUAL OUTPUT")
    print("="*70)
    
    # Get driver specifications
    print("\nEnter Driver Specifications:")
    fs = float(input("  Resonant Frequency (fs) in Hz [55]: ") or "55")
    Qts = float(input("  Total Q (Qts) [0.65]: ") or "0.65")
    Vas = float(input("  Compliance Volume (Vas) in liters [33]: ") or "33")
    Xmax = float(input("  Maximum Excursion (Xmax) in mm [6]: ") or "6")
    
    # Create optimizer
    opt = SpeakerOptimizer(fs, Qts, Vas, Xmax)
    
    # Design options
    print("\nDesign Options:")
    print("  1. Ported (Vented) - Extended bass, smaller volume [RECOMMENDED for Qts < 0.7]")
    print("  2. Sealed - Tight bass, accurate response")
    
    design_choice = input("Select design (1 or 2) [1]: ") or "1"
    
    if design_choice == "2":
        opt.box_type = "sealed"
        opt.target_Qtc = 1.0  # More peaked response for sealed
        success = opt.calculate_sealed_box()
    else:
        opt.box_type = "ported"
        opt.target_Qtc = 0.55  # Smooth response for ported
        success = opt.calculate_ported_box()
    
    if not success:
        print("ERROR: Cannot achieve target Qtc with this driver!")
        return
    
    # Customize box dimensions
    print(f"\nCalculated {opt.box_type} box volume: {opt.box_volume:.1f} liters")
    custom_volume = input("Accept this volume? (y/n) [y]: ") or "y"
    
    if custom_volume.lower() == "n":
        opt.box_volume = float(input(f"Enter desired volume in liters: "))
    
    # Calculate dimensions
    aspect_w = float(input("Width aspect ratio (1.0 for cube) [1.0]: ") or "1.0")
    aspect_h = float(input("Height aspect ratio (1.0 for cube) [1.4]: ") or "1.4")
    aspect_d = float(input("Depth aspect ratio (1.0 for cube) [1.0]: ") or "1.0")
    
    opt.calculate_dimensions(aspect_w, aspect_h, aspect_d)
    
    # Port customization (for ported design)
    if opt.box_type == "ported":
        print(f"\nPort Design:")
        custom_port = input("Customize port? (y/n) [n]: ") or "n"
        if custom_port.lower() == "y":
            opt.port_diameter = float(input(f"Port diameter in mm [50]: ") or "50")
            opt.port_tune_freq = float(input(f"Port tuning frequency in Hz [50]: ") or "50")
        opt.calculate_port()
    
    # Print summary
    opt.print_summary()
    
    # Generate drawings
    generate_drawings = input("Generate visual drawings? (y/n) [y]: ") or "y"
    if generate_drawings.lower() == "y":
        drawer = EnclosureDrawer(opt)
        drawer.draw_all()
        print(f"Check the 'drawings' folder for your enclosure designs!")
    
    # Save parameters to file
    save_params = input("Save design to file? (y/n) [y]: ") or "y"
    if save_params.lower() == "y":
        filename = f"design_{opt.box_type}_{opt.box_volume:.0f}L.txt"
        with open(filename, 'w') as f:
            f.write(f"SPEAKER DESIGN PARAMETERS\n")
            f.write(f"{'='*50}\n\n")
            f.write(f"Driver: fs={fs}Hz, Qts={Qts}, Vas={Vas}L\n")
            f.write(f"Box Type: {opt.box_type.upper()}\n")
            f.write(f"Box Volume: {opt.box_volume:.1f} liters\n")
            f.write(f"Dimensions: {opt.box_width:.0f} × {opt.box_height:.0f} × {opt.box_depth:.0f} mm\n")
            if opt.box_type == "ported":
                f.write(f"Port: {opt.port_diameter}mm dia × {opt.port_length:.0f}mm L @ {opt.port_tune_freq}Hz\n")
            f.write(f"Bass (-3dB): ~{opt.fc:.0f} Hz\n")
            f.write(f"Sensitivity: {opt.get_sensitivity():.1f} dB\n")
        print(f"Design saved to: {filename}")


if __name__ == "__main__":
    interactive_design()
