import { useEffect, useState } from "react";
import api from "../../services/api";
import AccountCircleIcon from '@mui/icons-material/AccountCircle';
import EmailIcon from '@mui/icons-material/Email';
import PhoneIcon from '@mui/icons-material/Phone';
import HomeIcon from '@mui/icons-material/Home';
import StarIcon from '@mui/icons-material/Star';
import InfoIcon from '@mui/icons-material/Info';

function PerfilProveedor() {
  const [perfil, setPerfil] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get("/perfil")
      .then(res => {
        setPerfil(res.data.usuario);
        setLoading(false);
      })
      .catch(err => {
        console.error("Error cargando perfil:", err);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-[400px]">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto py-8 px-4 animate-fadeIn">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-800 flex items-center gap-3">
          <AccountCircleIcon className="text-blue-600" fontSize="large" />
          Mi Perfil de Proveedor
        </h1>
        <p className="text-gray-600 mt-2">Información de contacto y calificación en el sistema.</p>
      </div>

      <div className="bg-white rounded-2xl shadow-lg shadow-blue-500/5 overflow-hidden border border-gray-100">
        <div className="bg-gradient-to-r from-blue-700 to-indigo-800 h-32 relative">
           <div className="absolute -bottom-12 left-8 p-1 bg-white rounded-2xl shadow-xl">
             <div className="w-24 h-24 bg-blue-100 text-blue-700 rounded-xl flex items-center justify-center font-bold text-4xl">
               {perfil?.nombre?.charAt(0) || "P"}
             </div>
           </div>
        </div>

        <div className="pt-16 pb-8 px-8">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mt-4">
            
            {/* Nombre */}
            <div className="flex items-start gap-4 p-4 rounded-xl hover:bg-gray-50 transition-colors">
              <div className="p-2 bg-blue-50 text-blue-600 rounded-lg">
                <AccountCircleIcon />
              </div>
              <div className="flex flex-col">
                <label className="text-xs font-semibold text-gray-500 uppercase tracking-wider mb-1">Nombre Comercial</label>
                <span className="text-lg font-bold text-gray-800">{perfil?.nombre}</span>
              </div>
            </div>

            {/* Correo */}
            <div className="flex items-start gap-4 p-4 rounded-xl hover:bg-gray-50 transition-colors">
              <div className="p-2 bg-blue-50 text-blue-600 rounded-lg">
                <EmailIcon />
              </div>
              <div className="flex flex-col">
                <label className="text-xs font-semibold text-gray-500 uppercase tracking-wider mb-1">Correo Electrónico</label>
                <span className="text-lg font-bold text-gray-800">{perfil?.correo}</span>
              </div>
            </div>

            {/* Teléfono/Contacto */}
            <div className="flex items-start gap-4 p-4 rounded-xl hover:bg-gray-50 transition-colors">
              <div className="p-2 bg-blue-50 text-blue-600 rounded-lg">
                <PhoneIcon />
              </div>
              <div className="flex flex-col">
                <label className="text-xs font-semibold text-gray-500 uppercase tracking-wider mb-1">Contacto / Teléfono</label>
                <span className="text-lg font-bold text-gray-800">{perfil?.contacto}</span>
              </div>
            </div>

            {/* Dirección */}
            <div className="flex items-start gap-4 p-4 rounded-xl hover:bg-gray-50 transition-colors">
              <div className="p-2 bg-blue-50 text-blue-600 rounded-lg">
                <HomeIcon />
              </div>
              <div className="flex flex-col">
                <label className="text-xs font-semibold text-gray-500 uppercase tracking-wider mb-1">Dirección Física</label>
                <span className="text-lg font-bold text-gray-800">{perfil?.direccion}</span>
              </div>
            </div>

            {/* Calificación */}
            <div className="flex items-start gap-4 p-4 rounded-xl hover:bg-gray-50 transition-colors">
              <div className="p-2 bg-yellow-50 text-yellow-600 rounded-lg">
                <StarIcon />
              </div>
              <div className="flex flex-col">
                <label className="text-xs font-semibold text-gray-500 uppercase tracking-wider mb-1">Nivel de Confianza</label>
                <div className="flex items-center gap-1">
                  {[...Array(5)].map((_, i) => (
                    <StarIcon key={i} className={i < (perfil?.calificacion || 0) ? "text-yellow-500" : "text-gray-200"} fontSize="small" />
                  ))}
                  <span className="ml-2 font-bold text-gray-700">{perfil?.calificacion}/5</span>
                </div>
              </div>
            </div>
          </div>

          <div className="mt-12 p-6 bg-blue-50 border border-blue-100 rounded-2xl flex items-center gap-6">
            <div className="p-3 bg-blue-100 text-blue-700 rounded-full">
              <InfoIcon />
            </div>
            <div className="flex-1">
              <h3 className="font-bold text-blue-900">Modo Solo Lectura</h3>
              <p className="text-blue-700 text-sm">
                No puede modificar sus datos de forma directa. Si necesita actualizar su información, por favor contacte al administrador del sistema.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default PerfilProveedor;
