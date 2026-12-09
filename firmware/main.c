
#define F_CPU 16000000UL    // 16MHz

#include <avr/delay.h>
#include <avr/io.h>
#include <util/delay.h>

int main( void ) {

    DDRB |= ( 1 << DDB5 );

    while( 1 ) {
        PORTB ^= ( 1 << PORTB5 );

        _delay_us( 200 );
    }

    return 0;
}
