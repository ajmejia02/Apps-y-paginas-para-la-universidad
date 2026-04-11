import { useRef } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { OrbitControls, Environment, Float, ContactShadows } from '@react-three/drei';

function ShoePlaceholder({ color }) {
  const meshRef = useRef();

  useFrame((state) => {
    const t = state.clock.getElapsedTime();
    meshRef.current.rotation.y = Math.sin(t / 4) / 4;
    meshRef.current.rotation.z = Math.sin(t / 4) / 4;
    meshRef.current.position.y = Math.sin(t / 1.5) / 10;
  });

  return (
    <group ref={meshRef}>
      <mesh castShadow receiveShadow position={[0, 0, 0]}>
        <boxGeometry args={[1, 0.5, 2]} />
        <meshStandardMaterial color={color || '#ff5500'} roughness={0.2} metalness={0.8} />
      </mesh>
      <mesh castShadow receiveShadow position={[0, 0.4, -0.2]}>
        <boxGeometry args={[0.8, 0.4, 1.2]} />
        <meshStandardMaterial color={color || '#ff5500'} roughness={0.2} metalness={0.8} />
      </mesh>
    </group>
  );
}

export default function ProductModel() {
  return (
    <div className="w-full h-[400px] md:h-[500px] bg-gray-50 dark:bg-zinc-800/50 rounded-2xl overflow-hidden cursor-grab active:cursor-grabbing">
      <Canvas shadows camera={{ position: [0, 2, 5], fov: 45 }}>
        <ambientLight intensity={0.5} />
        <spotLight position={[10, 10, 10]} angle={0.15} penumbra={1} intensity={1} castShadow />
        <pointLight position={[-10, -10, -10]} intensity={0.5} />

        <Float speed={2} rotationIntensity={0.5} floatIntensity={1}>
          <ShoePlaceholder />
        </Float>

        <ContactShadows position={[0, -1.5, 0]} opacity={0.4} scale={10} blur={2} far={4} />
        <Environment preset="city" />
        <OrbitControls enableZoom={false} enablePan={false} autoRotate autoRotateSpeed={1} />
      </Canvas>
    </div>
  );
}
