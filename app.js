// app.js

const SOAP_URL = 'http://127.0.0.1:8000/'; 
const REST_URL = 'http://localhost:10101/curso';

// ==========================================================
// MÓDULO 1: ALUMNO (SOAP - Python)
// Solo Registrar y Editar/Eliminar
// ==========================================================

function registrarAlumno() {
    const nombre = document.getElementById('alumno-nombre').value;
    const apellido = document.getElementById('alumno-apellido').value;
    const email = document.getElementById('alumno-email').value;
    const fecha = document.getElementById('alumno-fecha').value;
    const genero = document.getElementById('alumno-genero').value;
    
    // Construir el XML de la solicitud SOAP (create_alumno)
    const soapEnvelope = `
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
    <soap:Body>
        <web:create_alumno xmlns:web="uni.uav.mx">
            <web:nombre>${nombre}</web:nombre>
            <web:apellido>${apellido}</web:apellido>
            <web:email>${email}</web:email>
            <web:fecha_nacimiento>${fecha}</web:fecha_nacimiento>
            <web:genero>${genero}</web:genero>
        </web:create_alumno>
    </soap:Body>
</soap:Envelope>
    `.trim();

    fetch(SOAP_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'text/xml; charset=utf-8' },
        body: soapEnvelope
    })
    .then(response => response.text())
    .then(data => {
        const parser = new DOMParser();
        const xmlDoc = parser.parseFromString(data, "text/xml");
        const result = xmlDoc.getElementsByTagName('create_alumnoResult')[0];
        
        if (result) {
            document.getElementById('output-alumno').textContent = 
                `✅ Registrado. Matrícula: ${result.textContent}\nRespuesta completa:\n${data}`;
        } else {
            const faultString = xmlDoc.getElementsByTagName('faultstring')[0]?.textContent || 'Error desconocido al registrar.';
            document.getElementById('output-alumno').textContent = `❌ ERROR: ${faultString}`;
        }
    })
    .catch(error => {
        document.getElementById('output-alumno').textContent = '❌ Error de conexión con el servicio SOAP.';
        console.error('Error:', error);
    });
}

function editarAlumno() {
    const matricula = document.getElementById('alumno-matricula').value;
    if (!matricula) {
        alert("Ingrese una matrícula para editar.");
        return;
    }
    
    // Lógica para llamar a update_alumno_details con los datos del formulario...
    alert(`Llamando a update_alumno_details para Matrícula ${matricula}. (Se requiere implementar la lógica de lectura previa y el XML del método update)`);
    // Implementación real requeriría construir el XML para update_alumno_details
}

// 🚫 FUNCIÓN consultarAlumno() HA SIDO ELIMINADA 🚫


// ==========================================================
// MÓDULO 2: CURSO (REST - Java)
// Solo Registrar y Eliminar
// ==========================================================

function registrarCurso() {
    const nombre = document.getElementById('curso-nombre').value;
    const creditos = parseInt(document.getElementById('curso-creditos').value);
    const fechaInicio = document.getElementById('curso-fecha-inicio').value;
    
    const cursoData = {
        nombre: nombre,
        descripcion: "Registrado desde el frontend web unificado.",
        creditos: creditos,
        fechaInicio: fechaInicio
        // fechaFin y otros campos se omiten o se añaden si son obligatorios
    };

    fetch(REST_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(cursoData)
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById('output-curso').textContent = `✅ Registrado REST. ID: ${data.id}\n${JSON.stringify(data, null, 2)}`;
    })
    .catch(error => {
        document.getElementById('output-curso').textContent = '❌ Error de conexión con API REST.';
        console.error('Error:', error);
    });
}


function eliminarCurso() {
    const id = document.getElementById('curso-id').value;
    if (!id) {
        alert("Ingrese un ID de curso para eliminar.");
        return;
    }
    
    fetch(`${REST_URL}/${id}`, {
        method: 'DELETE'
    })
    .then(response => {
        if (response.status === 204) {
            document.getElementById('output-curso').textContent = `✅ Eliminación REST Exitosa (ID: ${id}).`;
        } else if (response.status === 404) {
             document.getElementById('output-curso').textContent = `❌ Error: Curso con ID ${id} no encontrado.`;
        } else {
             document.getElementById('output-curso').textContent = `❌ Error al eliminar. Código: ${response.status}`;
        }
    })
    .catch(error => {
        document.getElementById('output-curso').textContent = '❌ Error de conexión al eliminar.';
    });
}

// 🚫 FUNCIÓN consultarCurso() HA SIDO ELIMINADA 🚫