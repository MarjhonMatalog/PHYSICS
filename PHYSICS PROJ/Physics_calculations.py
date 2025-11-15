# physics_calculations.py
import math


class PhysicsBackend:
    def __init__(self):
        self.gravity = 9.8  # m/s²

    # ========== KINEMATICS METHODS ==========

    def calculate_kinematics(self, u=None, v=None, a=None, t=None, s=None):
        """
        Calculate kinematics using the equations of motion
        u = initial velocity, v = final velocity, a = acceleration, t = time, s = displacement
        """
        try:
            results = {}

            # Case 1: Find final velocity (v)
            if u is not None and a is not None and t is not None and v is None:
                v = u + a * t
                results['final_velocity'] = v

            # Case 2: Find displacement (s)
            if u is not None and a is not None and t is not None and s is None:
                s = u * t + 0.5 * a * t * t
                results['displacement'] = s

            # Case 3: Find final velocity without time (v² = u² + 2as)
            if u is not None and a is not None and s is not None and v is None:
                v = math.sqrt(u * u + 2 * a * s)
                results['final_velocity'] = v

            # Case 4: Find initial velocity (u)
            if v is not None and a is not None and t is not None and u is None:
                u = v - a * t
                results['initial_velocity'] = u

            # Case 5: Find acceleration (a)
            if u is not None and v is not None and t is not None and a is None:
                a = (v - u) / t
                results['acceleration'] = a

            # Case 6: Find time (t)
            if u is not None and v is not None and a is not None and t is None:
                t = (v - u) / a
                results['time'] = t

            # Calculate speed (magnitude of velocity)
            if v is not None:
                results['speed'] = abs(v)

            # Calculate average velocity if displacement and time are known
            if s is not None and t is not None:
                results['average_velocity'] = s / t

            return results

        except Exception as e:
            return {'error': str(e)}

    # ========== NEWTON'S LAW METHODS ==========

    def calculate_newtons_law(self, force=None, mass=None, acceleration=None):
        """
        Calculate using F = ma
        """
        try:
            results = {}

            # Calculate Force
            if mass is not None and acceleration is not None and force is None:
                force = mass * acceleration
                results['force'] = force

            # Calculate Acceleration
            if force is not None and mass is not None and acceleration is None:
                acceleration = force / mass
                results['acceleration'] = acceleration

            # Calculate Mass
            if force is not None and acceleration is not None and mass is None:
                mass = force / acceleration
                results['mass'] = mass

            # Calculate weight if mass is known
            if mass is not None:
                results['weight'] = mass * self.gravity

            return results

        except Exception as e:
            return {'error': str(e)}

    # ========== ENERGY METHODS ==========

    def calculate_energy(self, mass=None, velocity=None, height=None, ke=None, pe=None):
        """
        Calculate Potential Energy (PE = mgh) and Kinetic Energy (KE = 1/2 mv²)
        """
        try:
            results = {}

            # Calculate Potential Energy
            if mass is not None and height is not None and pe is None:
                pe = mass * self.gravity * height
                results['potential_energy'] = pe

            # Calculate Kinetic Energy
            if mass is not None and velocity is not None and ke is None:
                ke = 0.5 * mass * velocity * velocity
                results['kinetic_energy'] = ke

            # Calculate mass from PE
            if pe is not None and height is not None and mass is None:
                mass = pe / (self.gravity * height)
                results['mass'] = mass

            # Calculate height from PE
            if pe is not None and mass is not None and height is None:
                height = pe / (mass * self.gravity)
                results['height'] = height

            # Calculate velocity from KE
            if ke is not None and mass is not None and velocity is None:
                velocity = math.sqrt((2 * ke) / mass)
                results['velocity'] = velocity

            # Calculate mass from KE
            if ke is not None and velocity is not None and mass is None:
                mass = (2 * ke) / (velocity * velocity)
                results['mass'] = mass

            # Calculate total energy
            total_energy = 0
            if 'potential_energy' in results:
                total_energy += results['potential_energy']
            if 'kinetic_energy' in results:
                total_energy += results['kinetic_energy']
            if pe is not None:
                total_energy += pe
            if ke is not None:
                total_energy += ke

            if total_energy > 0:
                results['total_energy'] = total_energy

            return results

        except Exception as e:
            return {'error': str(e)}

    # ========== MOMENTUM METHODS ==========

    def calculate_momentum(self, mass1=None, velocity1=None, mass2=None, velocity2=None,
                           momentum1=None, momentum2=None, total_momentum=None):
        """
        Calculate momentum (p = mv) and conservation of momentum
        """
        try:
            results = {}

            # Calculate momentum for object 1
            if mass1 is not None and velocity1 is not None and momentum1 is None:
                momentum1 = mass1 * velocity1
                results['momentum1'] = momentum1

            # Calculate momentum for object 2
            if mass2 is not None and velocity2 is not None and momentum2 is None:
                momentum2 = mass2 * velocity2
                results['momentum2'] = momentum2

            # Calculate total momentum
            if momentum1 is not None and momentum2 is not None and total_momentum is None:
                total_momentum = momentum1 + momentum2
                results['total_momentum'] = total_momentum
            elif 'momentum1' in results and 'momentum2' in results:
                results['total_momentum'] = results['momentum1'] + results['momentum2']

            # Calculate velocity from momentum
            if momentum1 is not None and mass1 is not None and velocity1 is None:
                velocity1 = momentum1 / mass1
                results['velocity1'] = velocity1

            if momentum2 is not None and mass2 is not None and velocity2 is None:
                velocity2 = momentum2 / mass2
                results['velocity2'] = velocity2

            # Calculate mass from momentum
            if momentum1 is not None and velocity1 is not None and mass1 is None:
                mass1 = momentum1 / velocity1
                results['mass1'] = mass1

            if momentum2 is not None and velocity2 is not None and mass2 is None:
                mass2 = momentum2 / velocity2
                results['mass2'] = mass2

            return results

        except Exception as e:
            return {'error': str(e)}