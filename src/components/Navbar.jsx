import { Link } from 'react-router-dom';
import { ShoppingCart, Moon, Sun, User } from 'lucide-react';
import { useStore } from '../store';

export default function Navbar() {
  const cart = useStore((state) => state.cart);
  const darkMode = useStore((state) => state.darkMode);
  const toggleDarkMode = useStore((state) => state.toggleDarkMode);
  const user = useStore((state) => state.user);

  const cartItemsCount = cart.reduce((acc, item) => acc + item.quantity, 0);

  return (
    <nav className="sticky top-0 z-50 bg-white dark:bg-zinc-900 border-b border-gray-100 dark:border-zinc-800 transition-colors duration-200">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex items-center">
            <Link to="/" className="flex-shrink-0 flex items-center">
              <span className="font-sans font-bold text-2xl tracking-tighter text-black dark:text-white lowercase">yeezus.</span>
            </Link>
          </div>
          <div className="flex items-center space-x-4">
            <button
              onClick={toggleDarkMode}
              className="p-2 text-gray-400 hover:text-black dark:hover:text-white transition-colors"
              aria-label="Toggle dark mode"
            >
              {darkMode ? <Sun size={20} /> : <Moon size={20} />}
            </button>

            <Link
              to="/login"
              className="flex items-center p-2 text-gray-400 hover:text-black dark:hover:text-white transition-colors"
            >
              <User size={20} />
              {user && <span className="ml-2 text-sm font-medium">{user}</span>}
            </Link>

            <Link
              to="/cart"
              className="flex items-center p-2 text-gray-400 hover:text-black dark:hover:text-white transition-colors relative"
            >
              <ShoppingCart size={20} />
              {cartItemsCount > 0 && (
                <span className="absolute top-0 right-0 inline-flex items-center justify-center px-1.5 py-0.5 text-xs font-bold leading-none text-white transform translate-x-1/4 -translate-y-1/4 bg-orange-500 rounded-full">
                  {cartItemsCount}
                </span>
              )}
            </Link>
          </div>
        </div>
      </div>
    </nav>
  );
}
