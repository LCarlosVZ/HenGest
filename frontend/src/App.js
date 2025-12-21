// src/App.js
import { BrowserRouter as Router, Routes, Route, Link } from "react-router-dom";

import Proveedores from "./components/Proveedores";
import Avicultores from "./components/Avicultores";
import Veterinarios from "./components/Veterinarios";

function App() {
  return (
    <Router>
      <div className="p-6">
        <h1 className="text-3xl font-bold mb-4 text-blue-700">HENGEST</h1>

        <nav className="flex gap-4 mb-6">
          <Link to="/proveedores" className="text-blue-600 hover:underline">
            Proveedores
          </Link>
          <Link to="/avicultores" className="text-blue-600 hover:underline">
            Avicultores
          </Link>
          <Link to="/veterinarios" className="text-blue-600 hover:underline">
            Avicultores
          </Link>
        </nav>

        <Routes>
          <Route path="/" element={<h2>Inicio del sistema HENGEST</h2>} />
          <Route path="/proveedores" element={<Proveedores />} />
          <Route path="/avicultores" element={<Avicultores />} />
          <Route path="/veterinarios" element={<Veterinarios />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
