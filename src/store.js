import { create } from 'zustand';

export const useStore = create((set) => ({
  cart: [],
  user: null,
  darkMode: false,

  addToCart: (product, size) => set((state) => {
    const existingItem = state.cart.find(item => item.id === product.id && item.size === size);
    if (existingItem) {
      return {
        cart: state.cart.map(item =>
          item.id === product.id && item.size === size
            ? { ...item, quantity: item.quantity + 1 }
            : item
        )
      };
    }
    return { cart: [...state.cart, { ...product, size, quantity: 1 }] };
  }),

  removeFromCart: (productId, size) => set((state) => ({
    cart: state.cart.filter(item => !(item.id === productId && item.size === size))
  })),

  login: (username) => set({ user: username }),
  logout: () => set({ user: null }),

  toggleDarkMode: () => set((state) => {
    const newDarkMode = !state.darkMode;
    if (newDarkMode) {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
    return { darkMode: newDarkMode };
  }),
}));
