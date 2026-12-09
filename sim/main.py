
# Model
# h(t) = ( t^2 )/2 * [ ( F/m ) - g ]

import matplotlib.pyplot as plt
import numpy as np

def simulator( Kp_i, b_i, Kd_i, c_i, Ki_i ):
    
    # Controller coeficients
    Kp = Kp_i
    b = b_i
    Kd = Kd_i
    Ki = Ki_i

    g = 9.80665

    h_target = 2
    
    F = 0.0
    m = 10 / g
    a = ( F / m ) - g

    # Initial conditions
    h = 0.0
    t = 0.0
    v = 0
    dt = 0.02

    # Errors
    error = ( b * h_target ) - h
    error_prior = error

    h_target_data = [ 2 ]
    h_data = [ h ]
    t_data = [ t ]
    a_data = [ a ]
    thrust_t = [ F ]

    error_prior = error
    integral_prior = 0

    while t < 100:

        if( t == 10 ): h_taget = 8
        if( t == 20 ): h_target = 5
        if( t == 21 ): h_target = 7
        if( t == 50 ): h_target = 20
        if( t == 79 ): h_target = 10
        if( t == 90 ): h_target = 2

        error = h_target - h
        F_prior = F
        F = ( Kp * ( b * h_target - h ) ) + ( Ki * ( integral_prior + ( error * dt ) ) ) + ( Kd * ( ( error - error_prior ) / dt ) )

        # Slew rate limiter
        # "Lag" of the motor to provide thrust... 0.8N / 20ms per motor
        if F > F_prior + 3.2:
            F = F_prior + 3.2
        if F < F_prior - 3.2:
            F = F_prior - 3.2
    
        F_prior = F
        integral_prior = integral_prior + error * dt

        error_prior = error

        a = ( F / m ) - g
        v = v + ( a * dt )
        h = h + ( v * dt )

        # Minimum altitude limiter
        if h < 0:
            h = 0
            v = 0

        # Thrust limiter
        # Max: 50N
        # Min: 4N
        if F < 4: F = 4
        if F > 40: F = 40

        t = round( t + dt, 2 )

        t_data.append( t )
        h_data.append( h )
        a_data.append( a )
        thrust_t.append( F )
        h_target_data.append( h_target )

    fig, ( ax1, ax2 ) = plt.subplots( 2, 1 )

    ax1.plot( t_data, h_data, label='h(t)' )
    ax1.plot( t_data, h_target_data, label='target' )
    ax1.set_ylabel( 'Elevation' )
    ax1.set_xlabel( 'Time(s)' )
    ax1.grid( )
    ax1.legend( )

    ax2.plot( t_data, thrust_t, label = f'Kp, Kd = [{ Kp }, { Kd }]' )
    ax2.set_ylabel( 'Thrust' )
    ax2.set_xlabel( 'Time(s)' )
    ax2.grid( )
    ax2.legend( )
    
    plt.show()

if __name__ == "__main__":
    simulator( 16, 1, 16, 1, 1.6 )
