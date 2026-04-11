import { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { products, sizes } from '../data/products';
import { useStore } from '../store';
import ProductModel from '../components/ProductModel';

export default function ProductDetails() {
  const { id } = useParams();
  const navigate = useNavigate();
  const product = products.find(p => p.id === parseInt(id));
  const addToCart = useStore(state => state.addToCart);

  const [selectedSize, setSelectedSize] = useState('');

  if (!product) {
    return <div className="text-center py-20 text-black dark:text-white">Producto no encontrado</div>;
  }

  const handleAddToCart = () => {
    if (!selectedSize) {
      alert("Por favor, selecciona una talla primero.");
      return;
    }
    addToCart(product, selectedSize);
    navigate('/cart');
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div className="grid grid-cols-1 md:grid-cols-2 gap-12 items-start">

        {/* Left column - 3D Preview */}
        <div className="space-y-4">
          <div className="bg-gray-50 dark:bg-zinc-800 rounded-3xl p-2 relative">
            <span className="absolute top-6 left-6 z-10 bg-black/10 dark:bg-white/10 backdrop-blur px-3 py-1 rounded-full text-xs font-medium text-black dark:text-white">
              Vista 3D interactiva
            </span>
            <ProductModel />
          </div>
          <div className="flex gap-4 overflow-x-auto pb-4 hide-scrollbar">
            <div className="w-24 h-24 flex-shrink-0 rounded-xl overflow-hidden border-2 border-orange-500">
               <img src={product.image} alt="thumbnail" className="w-full h-full object-cover" />
            </div>
            {/* Mocking other angles */}
            <div className="w-24 h-24 flex-shrink-0 rounded-xl overflow-hidden bg-gray-100 dark:bg-zinc-800 opacity-50"></div>
            <div className="w-24 h-24 flex-shrink-0 rounded-xl overflow-hidden bg-gray-100 dark:bg-zinc-800 opacity-50"></div>
          </div>
        </div>

        {/* Right column - Details */}
        <div className="flex flex-col pt-4 md:pt-10">
          <p className="text-sm text-gray-500 dark:text-gray-400 font-medium uppercase tracking-wider mb-2">
            {product.brand} • {product.category}
          </p>
          <h1 className="text-4xl font-bold text-black dark:text-white mb-4 tracking-tight">
            {product.name}
          </h1>
          <p className="text-2xl font-medium text-black dark:text-white mb-6">
            ${product.price.toFixed(2)}
          </p>

          <p className="text-gray-600 dark:text-gray-300 leading-relaxed mb-8">
            {product.description}
          </p>

          <div className="mb-8">
            <div className="flex justify-between mb-2">
              <span className="text-sm font-medium text-black dark:text-white">Talla</span>
              <span className="text-sm text-gray-500 cursor-pointer hover:text-black dark:hover:text-white transition-colors">Guía de tallas</span>
            </div>
            <div className="grid grid-cols-5 gap-3">
              {sizes.map((size) => (
                <button
                  key={size}
                  onClick={() => setSelectedSize(size)}
                  className={`py-3 rounded-xl font-medium transition-all duration-200 border-2 ${
                    selectedSize === size
                      ? 'border-orange-500 bg-orange-500 text-white'
                      : 'border-gray-200 dark:border-zinc-700 hover:border-black dark:hover:border-white text-black dark:text-white'
                  }`}
                >
                  {size}
                </button>
              ))}
            </div>
          </div>

          <button
            onClick={handleAddToCart}
            className="w-full bg-black dark:bg-white text-white dark:text-black py-4 rounded-full font-bold text-lg hover:bg-orange-500 dark:hover:bg-orange-500 hover:text-white transition-colors duration-300 transform active:scale-[0.98]"
          >
            Agregar al carrito
          </button>
        </div>
      </div>
    </div>
  );
}
