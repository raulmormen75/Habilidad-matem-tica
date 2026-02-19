import { ButtonHTMLAttributes, forwardRef } from 'react';
import { motion, HTMLMotionProps } from 'framer-motion';
import { cn } from '../../utils/cn';

interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
    variant?: 'primary' | 'secondary' | 'success' | 'danger' | 'ghost';
    size?: 'sm' | 'md' | 'lg';
}

type CombinedProps = ButtonProps & HTMLMotionProps<"button">;

export const Button = forwardRef<HTMLButtonElement, CombinedProps>(
    ({ className, variant = 'primary', size = 'md', children, ...props }, ref) => {

        const variants = {
            // 3D Primary Button
            primary: [
                'bg-gradient-to-b from-ifr-blue to-[#13153d] text-white',
                'shadow-[0_4px_0_#0a0c20,0_6px_20px_rgba(28,30,90,0.4)]',
                'active:shadow-[0_0_0_#0a0c20] active:translate-y-1',
                'hover:brightness-110'
            ].join(' '),

            // Outline/Secondary
            secondary: [
                'bg-white/80 dark:bg-white/10 backdrop-blur-sm',
                'border-2 border-ifr-blue dark:border-white',
                'text-ifr-blue dark:text-white',
                'hover:bg-ifr-blue/5 dark:hover:bg-white/20',
                'shadow-lg shadow-indigo-500/10'
            ].join(' '),

            // 3D Success Button
            success: [
                'bg-gradient-to-b from-ifr-accent to-[#22b817] text-white font-bold',
                'shadow-[0_4px_0_#1a8a12,0_6px_20px_rgba(44,229,30,0.3)]',
                'active:shadow-[0_0_0_#1a8a12] active:translate-y-1',
                'hover:brightness-110'
            ].join(' '),

            // Danger
            danger: [
                'bg-gradient-to-b from-red-500 to-red-700 text-white',
                'shadow-[0_4px_0_#991b1b,0_6px_20px_rgba(239,68,68,0.3)]',
                'active:shadow-[0_0_0_#991b1b] active:translate-y-1'
            ].join(' '),

            // Ghost
            ghost: [
                'bg-transparent hover:bg-white/50 dark:hover:bg-white/10',
                'text-ifr-blue dark:text-white'
            ].join(' '),
        };

        const sizes = {
            sm: 'px-4 py-2 text-sm rounded-lg',
            md: 'px-6 py-3 text-base rounded-xl',
            lg: 'px-8 py-4 text-lg font-semibold rounded-2xl',
        };

        return (
            <motion.button
                ref={ref}
                whileTap={{ scale: 0.95 }}
                whileHover={{ scale: 1.02 }}
                className={cn(
                    'transition-all duration-150 flex items-center justify-center gap-2 outline-none focus:ring-2 focus:ring-ifr-accent/50 font-semibold',
                    variants[variant],
                    sizes[size],
                    className
                )}
                style={{ fontFamily: 'Montserrat, sans-serif' }}
                {...props}
            >
                {children}
            </motion.button>
        );
    }
);

Button.displayName = 'Button';
