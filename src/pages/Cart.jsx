import { useStore } from '../store';
import { Link } from 'react-router-dom';
import { Trash2 } from 'lucide-react';

export default function Cart() {
  const cart = useStore(state => state.cart);
  const removeFromCart = useStore(state => state.removeFromCart);

  const total = cart.reduce((acc, item) => acc + (item.price * item.quantity), 0);

  if (cart.length === 0) {
    return (
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 text-center">
        <h2 className="text-3xl font-bold text-black dark:text-white mb-4">Tu carrito está vacío</h2>
        <p className="text-gray-500 dark:text-gray-400 mb-8">Parece que aún no has agregado nada.</p>
        <Link to="/" className="inline-block bg-black dark:bg-white text-white dark:text-black px-8 py-3 rounded-full font-bold hover:bg-orange-500 dark:hover:bg-orange-500 dark:hover:text-white transition-colors">
          Explorar productos
        </Link>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <h1 className="text-3xl font-bold text-black dark:text-white mb-8 tracking-tight">Tu carrito</h1>

      <div className="flex flex-col lg:flex-row gap-12">
        <div className="flex-1 space-y-6">
          {cart.map((item) => (
            <div key={`${item.id}-${item.size}`} className="flex items-center gap-6 p-4 bg-gray-50 dark:bg-zinc-900 rounded-2xl border border-gray-100 dark:border-zinc-800">
              <div className="w-24 h-24 rounded-xl overflow-hidden bg-white dark:bg-zinc-800 flex-shrink-0">
                <img src={item.image} alt={item.name} className="w-full h-full object-cover" />
              </div>
              <div className="flex-1">
                <h3 className="text-lg font-bold text-black dark:text-white">{item.name}</h3>
                <p className="text-gray-500 dark:text-gray-400 text-sm mb-1">{item.brand} • Talla: {item.size}</p>
                <div className="flex items-center justify-between mt-2">
                  <p className="font-medium text-black dark:text-white">${item.price.toFixed(2)} <span className="text-sm text-gray-500">x{item.quantity}</span></p>
                  <button
                    onClick={() => removeFromCart(item.id, item.size)}
                    className="p-2 text-gray-400 hover:text-red-500 transition-colors rounded-full hover:bg-red-50 dark:hover:bg-red-900/20"
                  >
                    <Trash2 size={18} />
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>

        <div className="w-full lg:w-96">
          <div className="bg-gray-50 dark:bg-zinc-900 rounded-3xl p-6 border border-gray-100 dark:border-zinc-800 sticky top-24">
            <h2 className="text-xl font-bold text-black dark:text-white mb-6">Resumen</h2>

            <div className="space-y-4 mb-6">
              <div className="flex justify-between text-gray-600 dark:text-gray-400">
                <span>Subtotal</span>
                <span>${total.toFixed(2)}</span>
              </div>
              <div className="flex justify-between text-gray-600 dark:text-gray-400">
                <span>Envío</span>
                <span>Gratis</span>
              </div>
              <div className="border-t border-gray-200 dark:border-zinc-800 pt-4 flex justify-between font-bold text-lg text-black dark:text-white">
                <span>Total</span>
                <span>${total.toFixed(2)}</span>
              </div>
            </div>

            <button className="w-full bg-orange-500 text-white py-4 rounded-xl font-bold text-lg hover:bg-orange-600 transition-colors shadow-lg shadow-orange-500/20">
              Proceder al pago
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
