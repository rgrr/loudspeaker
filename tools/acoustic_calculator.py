"""
Loudspeaker Acoustic Calculator
Calculations for bookshelf speaker design including:
- Thiele-Small parameters
- Enclosure volume
- Port tuning frequency
- System frequency response
- Crossover design basics
"""

import math
from dataclasses import dataclass
from typing import Tuple, Dict, List

# Constants
c = 343  # Speed of sound in m/s at 20°C

@dataclass
class DriverSpecs:
    """Driver specifications (Thiele-Small parameters)"""
    fs: float  # Resonant frequency (Hz)
    Qts: float  # Total Q at resonance
    Qms: float  # Mechanical Q
    Qes: float  # Electrical Q
    Vas: float  # Acoustic compliance equivalent volume (liters)
    Xmax: float  # Maximum excursion (mm)
    Sd: float  # Effective piston area (cm²)
    Re: float  # DC resistance (ohms)
    Le: float  # Voice coil inductance (mH)
    Z_nom: float  # Nominal impedance (ohms)


class EnclosureDesigner:
    """Calculate enclosure parameters for woofer design"""
    
    def __init__(self, woofer: DriverSpecs):
        self.woofer = woofer
    
    def calculate_sealed_enclosure(self, Vb: float) -> Dict[str, float]:
        """
        Calculate sealed box parameters.
        
        Args:
            Vb: Box volume in liters
            
        Returns:
            Dictionary with sealed box parameters
        """
        # Compliance ratio
        alpha = self.woofer.Vas / Vb
        
        # System Q
        Qb = 1 / (alpha / self.woofer.Qms + 1 / self.woofer.Qes)
        Qtc = math.sqrt(self.woofer.Qts**2 + Qb**2) if Qb > 0 else 0
        
        # System resonance frequency
        fc = self.woofer.fs * math.sqrt(1 + alpha)
        
        return {
            'Vb': Vb,
            'alpha': alpha,
            'Qb': Qb,
            'Qtc': Qtc,
            'fc': fc,
            'sealed_type': self._classify_sealed(Qtc)
        }
    
    def calculate_ported_enclosure(self, Vb: float, Fp: float) -> Dict[str, float]:
        """
        Calculate ported box parameters.
        
        Args:
            Vb: Box volume in liters
            Fp: Desired port tuning frequency (Hz)
            
        Returns:
            Dictionary with ported box parameters
        """
        alpha = self.woofer.Vas / Vb
        
        # Compliance ratio for ported design
        # Using Thiele-Small theory for ported enclosures
        h = Fp / self.woofer.fs
        
        # System resonance frequency (for ported box)
        fc_port = self.woofer.fs * math.sqrt(1 + alpha)
        
        return {
            'Vb': Vb,
            'Fp': Fp,
            'alpha': alpha,
            'h_ratio': h,
            'fc_port': fc_port,
            'ported_type': self._classify_ported(h)
        }
    
    def calculate_port_dimensions(self, Vb: float, Fp: float, 
                                 diameter: float = 50.0) -> Dict[str, float]:
        """
        Calculate port tube dimensions for desired tuning frequency.
        
        Args:
            Vb: Box volume in cm³
            Fp: Port tuning frequency (Hz)
            diameter: Port diameter in mm
            
        Returns:
            Port length in cm and other parameters
        """
        Vb_cm3 = Vb * 1000  # Convert liters to cm³
        d_cm = diameter / 10  # Convert mm to cm
        
        # Helmholtz resonator equation: f = c / (2π) * sqrt(A / (V * L))
        # Solving for L: L = A / (V * (2π*f/c)²)
        
        A = math.pi * (d_cm / 2)**2  # Cross-sectional area in cm²
        
        # Port length calculation
        L = (c * 100) / (2 * math.pi * Fp) * math.sqrt(A / Vb_cm3)
        
        # Effective length (accounting for end correction)
        L_eff = L + 1.7 * d_cm  # ~1.7 × diameter correction
        
        return {
            'diameter_mm': diameter,
            'length_cm': L,
            'length_eff_cm': L_eff,
            'area_cm2': A,
            'resonance_freq': Fp
        }
    
    @staticmethod
    def _classify_sealed(Qtc: float) -> str:
        """Classify sealed box alignment by Qtc"""
        if Qtc < 0.4:
            return "Overdamped (slow bass)"
        elif Qtc < 0.6:
            return "Butterworth (0.6) - neutral"
        elif Qtc < 0.9:
            return "Bessel (0.7-0.8) - slightly peaked"
        else:
            return "Chebyshev (peaky response)"
    
    @staticmethod
    def _classify_ported(h: float) -> str:
        """Classify ported box design by frequency ratio"""
        if h < 0.4:
            return "Deep bass (low Fp, large volume)"
        elif h < 0.6:
            return "Moderate bass extension"
        elif h < 0.8:
            return "Standard alignment"
        else:
            return "Peaky response (small volume, high Fp)"


class CrossoverDesigner:
    """Calculate passive crossover component values"""
    
    @staticmethod
    def calculate_first_order_lowpass(fc: float, impedance: float) -> Dict[str, float]:
        """
        Calculate first-order lowpass crossover (6 dB/octave).
        
        Args:
            fc: Crossover frequency (Hz)
            impedance: Driver impedance (ohms)
            
        Returns:
            Component values for L-pad
        """
        # For first-order: fc = 1 / (2π * R * C) or fc = R / (2π * L)
        
        # Using inductor: L = R / (2π * fc)
        L = impedance / (2 * math.pi * fc)
        
        # Using capacitor: C = 1 / (2π * R * fc)
        C = 1 / (2 * math.pi * impedance * fc)
        
        return {
            'order': 1,
            'slope_dB_octave': 6,
            'L_mH': L * 1000,
            'C_uF': C * 1e6,
            'impedance_ohm': impedance,
            'fc_Hz': fc
        }
    
    @staticmethod
    def calculate_second_order_lowpass(fc: float, impedance: float) -> Dict[str, float]:
        """
        Calculate second-order lowpass crossover (12 dB/octave).
        
        Args:
            fc: Crossover frequency (Hz)
            impedance: Driver impedance (ohms)
            
        Returns:
            Component values
        """
        wc = 2 * math.pi * fc
        
        # For Butterworth response (0.707 damping)
        L = impedance / wc
        C = 1 / (impedance * wc)
        
        return {
            'order': 2,
            'slope_dB_octave': 12,
            'L1_mH': L * 1000,
            'C1_uF': C * 1e6,
            'L2_mH': L * 1000,
            'C2_uF': C * 1e6,
            'impedance_ohm': impedance,
            'fc_Hz': fc
        }


class SystemAnalyzer:
    """Analyze complete system response"""
    
    @staticmethod
    def calculate_max_spl(driver: DriverSpecs, wattage: float) -> Tuple[float, float]:
        """
        Estimate maximum SPL.
        
        Args:
            driver: Driver specifications
            wattage: Amplifier power (watts)
            
        Returns:
            (SPL at 1m, SPL at 1W/1m)
        """
        # Efficiency reference: 1W @ 1m
        # Xmax-limited SPL approximation
        
        # SPL = 20*log10(p/20e-6) where p is pressure
        # Pressure increases with displacement, frequency, and impedance
        
        # Simple estimate: SPL_1W = 85 + 20*log10(Sd)
        # This is a rough approximation
        
        Sd_m2 = driver.Sd / 10000  # Convert cm² to m²
        SPL_1W_1m = 85 + 20 * math.log10(driver.Sd)
        SPL_max = SPL_1W_1m + 10 * math.log10(wattage)
        
        return SPL_1W_1m, SPL_max
    
    @staticmethod
    def frequency_response_estimate(fs: float, fc: float, Qtc: float, 
                                   frequencies: List[float]) -> List[float]:
        """
        Estimate magnitude response for sealed box.
        
        Args:
            fs: Driver resonance frequency
            fc: System resonance frequency
            Qtc: System Q
            frequencies: List of frequencies to evaluate
            
        Returns:
            Magnitude response in dB
        """
        # Second-order system response
        magnitude_dB = []
        for f in frequencies:
            s = 2j * math.pi * f / fc
            # Transfer function: H(s) = 1 / (1 + s/Qtc + s²)
            H = 1 / (1 + s / Qtc + s**2)
            magnitude = abs(H)
            magnitude_dB.append(20 * math.log10(magnitude + 1e-10))
        
        return magnitude_dB


# Example usage and helper functions
def print_design_summary(design_name: str, specs: Dict) -> None:
    """Pretty print design specifications"""
    print(f"\n{'='*60}")
    print(f"{design_name}")
    print(f"{'='*60}")
    for key, value in specs.items():
        if isinstance(value, float):
            print(f"{key:.<40} {value:>12.3f}")
        else:
            print(f"{key:.<40} {value:>12}")


def main():
    """Example calculation with typical bookshelf woofer"""
    
    # Example: 6.5" woofer specifications (typical bookshelf driver)
    woofer = DriverSpecs(
        fs=45.0,        # Resonant frequency (Hz)
        Qts=0.35,       # Total Q
        Qms=5.5,        # Mechanical Q
        Qes=0.38,       # Electrical Q
        Vas=22.0,       # Compliance volume (liters)
        Xmax=5.0,       # Maximum excursion (mm)
        Sd=130.0,       # Effective area (cm²)
        Re=6.0,         # DC resistance (ohms)
        Le=0.8,         # Voice coil inductance (mH)
        Z_nom=8.0       # Nominal impedance (ohms)
    )
    
    print("\n" + "="*60)
    print("LOUDSPEAKER ACOUSTIC CALCULATOR")
    print("="*60)
    
    print("\n1. WOOFER SPECIFICATIONS")
    print("-" * 60)
    print(f"Resonant Frequency (fs)........ {woofer.fs:.1f} Hz")
    print(f"Total Q (Qts).................. {woofer.Qts:.3f}")
    print(f"Vas (Compliance Volume)........ {woofer.Vas:.1f} liters")
    print(f"Maximum Excursion (Xmax)....... {woofer.Xmax:.1f} mm")
    print(f"Effective Piston Area (Sd)..... {woofer.Sd:.1f} cm²")
    
    # Enclosure design
    designer = EnclosureDesigner(woofer)
    
    print("\n2. SEALED BOX DESIGN")
    print("-" * 60)
    sealed_15L = designer.calculate_sealed_enclosure(15.0)
    print_design_summary("15 Liter Sealed Box", sealed_15L)
    
    sealed_25L = designer.calculate_sealed_enclosure(25.0)
    print_design_summary("25 Liter Sealed Box", sealed_25L)
    
    print("\n3. PORTED BOX DESIGN")
    print("-" * 60)
    ported_30L = designer.calculate_ported_enclosure(30.0, Fp=50.0)
    print_design_summary("30 Liter Box Tuned to 50 Hz", ported_30L)
    
    print("\n4. PORT DIMENSIONS")
    print("-" * 60)
    port_dims = designer.calculate_port_dimensions(
        Vb=30.0,  # 30 liters
        Fp=50.0,  # 50 Hz tuning
        diameter=50.0  # 50 mm diameter
    )
    print_design_summary("50 mm Diameter Port", port_dims)
    
    # Crossover design
    print("\n5. CROSSOVER DESIGN (8 Ohms)")
    print("-" * 60)
    xover_1st = CrossoverDesigner.calculate_first_order_lowpass(2500.0, 8.0)
    print_design_summary("1st Order LowPass at 2.5 kHz", xover_1st)
    
    xover_2nd = CrossoverDesigner.calculate_second_order_lowpass(2500.0, 8.0)
    print_design_summary("2nd Order LowPass at 2.5 kHz", xover_2nd)
    
    # System analysis
    print("\n6. SYSTEM PERFORMANCE")
    print("-" * 60)
    spl_1w, spl_max = SystemAnalyzer.calculate_max_spl(woofer, 50.0)
    print(f"SPL @ 1W/1m..................... {spl_1w:.1f} dB")
    print(f"SPL @ 50W (~17 dB higher)...... {spl_max:.1f} dB")
    
    print("\n" + "="*60)
    print("END OF CALCULATION")
    print("="*60)


if __name__ == "__main__":
    main()
