/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './templates/**/*.html',
    './home/templates/**/*.html',
    './blog/templates/**/*.html',
  ],
  theme: {
    extend: {
      colors: {
        ink: {
          950: '#142820',
          800: '#28513f',
          700: '#34664f',
          600: '#477c62',
        },
      },
    },
  },
  plugins: [],
};
