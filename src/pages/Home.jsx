import { Link } from 'react-router-dom';
import { products } from '../data/products';
/* eslint-disable-next-line no-unused-vars */
import { motion } from 'framer-motion';

export default function Home() {
  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div className="text-center mb-16">
        <h1 className="text-4xl md:text-6xl font-bold tracking-tighter mb-4 text-black dark:text-white">
          descubre tu estilo.
        </h1>
        <p className="text-lg text-gray-500 dark:text-gray-400">
          Las mejores marcas en ropa, zapatos y artículos deportivos.
        </p>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-8">
        {products.map((product, index) => (
          <motion.div
            key={product.id}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: index * 0.1 }}
            className="group"
          >
            <Link to={`/product/${product.id}`} className="block">
              <div className="relative aspect-square overflow-hidden rounded-2xl bg-gray-100 dark:bg-zinc-800 mb-4">
                <img
                  src={product.image}
                  alt={product.name}
                  className="object-cover w-full h-full transform transition-transform duration-500 group-hover:scale-105"
                />
                <div className="absolute top-4 left-4 bg-white/90 dark:bg-black/90 backdrop-blur px-3 py-1 rounded-full text-xs font-bold text-black dark:text-white uppercase tracking-wider">
                  {product.brand}
                </div>
              </div>
              <h3 className="text-lg font-bold text-black dark:text-white mb-1">
                {product.name}
              </h3>
              <p className="text-gray-500 dark:text-gray-400 text-sm mb-2">{product.category}</p>
              <p className="text-orange-500 font-bold">${product.price.toFixed(2)}</p>
            </Link>
          </motion.div>
        ))}
      </div>
    </div>
  );
}
