#!/usr/bin/env node

const fs = require('fs');
const path = require('path');
const { spawnSync } = require('child_process');

const CONECTORES = {
  'corte-constitucional': 'SÍ (Socrata + relatoría; alternativa Croma: corte_constitucional_rulings_search)',
  'consejo-estado': 'VÍA CROMA (consejo_estado_rulings_search), solo si la sesión tiene Croma; ver jac/datos/FUENTES-CROMA.md',
  'corte-suprema': 'VÍA CROMA (corte_suprema_rulings_search), solo si la sesión tiene Croma; ver jac/datos/FUENTES-CROMA.md',
  'superintendencia-sociedades': 'VÍA CROMA (supersociedades_relatoria_documents_search), solo si la sesión tiene Croma',
  'dian': 'VÍA CROMA (dian_doctrina_search), inestable; solo si la sesión tiene Croma',
  'socrata-corte-constitucional': 'SÍ (metadatos)',
  'relatoria-corte-constitucional': 'SÍ (existencia)',
  'rama-judicial-relatoria': 'SOLO DIAGNÓSTICO',
  'samai': 'SOLO DIAGNÓSTICO',
  'suin-normativo': 'PARCIAL (catálogo de 13 normas del Gestor Normativo)',
};

const CONFIG_FILE = process.env.JAC_MCP_CONFIG || path.join(process.cwd(), 'mcp-config.json');

class AgentJuridicoEspecializado {
  constructor() {
    this.config = this.loadConfig();
    this.transportes = {};
    this.inicializarTransportes();
  }

  loadConfig() {
    if (fs.existsSync(CONFIG_FILE)) {
      return JSON.parse(fs.readFileSync(CONFIG_FILE, 'utf8'));
    }
    return { version: '1.0', transports: {}, servers: {}, agents: {} };
  }

  saveConfig() {
    // Escribe solo si el contenido cambió: los comandos de lectura no deben reescribir el archivo.
    const contenido = JSON.stringify(this.config, null, 2) + '\n';
    if (fs.existsSync(CONFIG_FILE) && fs.readFileSync(CONFIG_FILE, 'utf8') === contenido) {
      return;
    }
    fs.writeFileSync(CONFIG_FILE, contenido);
  }

  inicializarTransportes() {
    const transportesOficiales = {
      'corte-constitucional': {
        type: 'http',
        url: 'https://www.corteconstitucional.gov.co',
        api: 'https://www.corteconstitucional.gov.co/wp-json/wp/v2',
        fuente: 'Corte Constitucional de Colombia',
        contenido: ['jurisprudencia', 'sentencias', 'auto-acordos'],
        verificado: true,
      },
      'consejo-estado': {
        type: 'http',
        url: 'https://www.consejodeestado.gov.co',
        api: 'https://www.consejodeestado.gov.co/web/guest',
        fuente: 'Consejo de Estado de Colombia',
        contenido: ['jurisprudencia', 'sentencias', 'decisiones'],
        verificado: true,
      },
      'corte-suprema': {
        type: 'http',
        url: 'https://www.cortesupremajusticia.gov.co',
        fuente: 'Corte Suprema de Justicia',
        contenido: ['jurisprudencia', 'sentencias', 'providencias'],
        verificado: true,
      },
      'diario-oficial': {
        type: 'http',
        url: 'https://www.diariooficial.gov.co',
        fuente: 'Diario Oficial de la República',
        contenido: ['decretos', 'resoluciones', 'normas', 'edictos'],
        verificado: true,
      },
      'suin-normativo': {
        type: 'http',
        url: 'https://www.funcionpublica.gov.co/eva/gestornormativo/inicio.aspx',
        fuente: 'Sistema Único de Información Normativa (SUIN)',
        contenido: ['leyes', 'decretos', 'resoluciones', 'normas'],
        verificado: true,
      },
      'congreso-republica': {
        type: 'http',
        url: 'https://www.congreso.gov.co',
        api: 'https://www.congreso.gov.co/comisiones/web/index.php',
        fuente: 'Congreso de la República de Colombia',
        contenido: ['proyectos-ley', 'leyes', 'actos-legislativos'],
        verificado: true,
      },
      'superintendencia-sociedades': {
        type: 'http',
        url: 'https://www.supersociedades.gov.co',
        fuente: 'Superintendencia de Sociedades',
        contenido: ['jurisprudencia', 'circulares', 'resoluciones'],
        verificado: true,
      },
      'dian': {
        type: 'http',
        url: 'https://www.dian.gov.co',
        fuente: 'Dirección de Impuestos y Aduanas Nacionales',
        contenido: ['normas-tributarias', 'conceptos', 'resoluciones'],
        verificado: true,
      }
    };

    // Agregar transportes oficiales a la configuración
    Object.entries(transportesOficiales).forEach(([nombre, config]) => {
      if (!this.config.transports[nombre]) {
        this.config.transports[nombre] = {
          ...config,
          enabled: true,
          createdAt: new Date().toISOString(),
          oficial: true,
        };
      }
    });

    this.saveConfig();
  }

  crearAgenteJuridico() {
    const agenteConfig = {
      nombre: 'Agente Jurídico Especializado JAC',
      tipo: 'investigador-juridico-automatizado',
      descripcion: 'Agente autónomo que consulta jurisprudencia, leyes, normas y decretos de fuentes oficiales colombianas',
      funciones: [
        'Búsqueda de jurisprudencia oficial',
        'Extracción de leyes y normas',
        'Consulta de decretos y resoluciones',
        'Análisis de procesos judiciales',
        'Verificación de datos vs fuentes oficiales',
        'Validación de información legal',
        'Generación de reportes jurídicos'
      ],
      fuentes: Object.keys(this.config.transports),
      capacidades: {
        'busqueda-jurisprudencia': {
          descripcion: 'Busca sentencias en bases de datos oficiales',
          fuentes: ['corte-constitucional', 'consejo-estado', 'corte-suprema'],
          validacion: true
        },
        'consulta-normas': {
          descripcion: 'Consulta leyes, decretos y resoluciones',
          fuentes: ['suin-normativo', 'diario-oficial'],
          validacion: true
        },
        'analisis-caso': {
          descripcion: 'Analiza un caso contra jurisprudencia oficial',
          fuentes: 'todas',
          validacion: true
        },
        'verificacion-datos': {
          descripcion: 'Verifica información legal contra múltiples fuentes',
          fuentes: 'todas',
          validacion: true
        },
        'generacion-reportes': {
          descripcion: 'Genera reportes jurídicos documentados',
          fuentes: 'todas',
          validacion: true
        }
      },
      verificacionDatos: {
        enabled: true,
        requiereMultiplesFuentes: true,
        validarContraOficial: true,
        evitarAlucinaciones: true
      },
      modo: 'automatizado',
      activado: true,
      createdAt: this.config.agents?.['juridico-especializado']?.createdAt || new Date().toISOString()
    };

    this.config.agents = this.config.agents || {};
    this.config.agents['juridico-especializado'] = agenteConfig;
    this.saveConfig();

    return agenteConfig;
  }

  listarFuentesOficiales() {
    console.log('\n📋 FUENTES OFICIALES COLOMBIANAS REGISTRADAS (solo las marcadas con conector local se consultan; el resto es referencia):');
    console.log('═'.repeat(80));

    const fuentes = Object.entries(this.config.transports)
      .filter(([_, config]) => config.oficial);

    fuentes.forEach(([nombre, config]) => {
      console.log(`\n• ${config.fuente}`);
      console.log(`  Nombre: ${nombre}`);
      console.log(`  URL: ${config.url}`);
      if (config.contenido) {
        console.log(`  Contenido: ${config.contenido.join(', ')}`);
      }
      console.log(`  Conector local: ${CONECTORES[nombre] || 'NO (solo referencia a la fuente; no se consulta automáticamente)'}`);
    });

    console.log('\n' + '═'.repeat(80));
    console.log(`Total de fuentes: ${fuentes.length}`);
  }

  activarAgenteJuridico() {
    const agente = this.crearAgenteJuridico();

    console.log('\n🤖 AGENTE JURÍDICO ESPECIALIZADO ACTIVADO');
    console.log('═'.repeat(80));
    console.log(`\nNombre: ${agente.nombre}`);
    console.log(`Tipo: ${agente.tipo}`);
    console.log(`Descripción: ${agente.descripcion}`);

    console.log('\n📚 Funciones disponibles:');
    agente.funciones.forEach(f => console.log(`  • ${f}`));

    console.log('\n🔍 Capacidades:');
    Object.entries(agente.capacidades).forEach(([cap, config]) => {
      console.log(`  • ${cap}: ${config.descripcion}`);
      console.log(`    Fuentes: ${Array.isArray(config.fuentes) ? config.fuentes.join(', ') : config.fuentes}`);
      console.log(`    Validación: ${config.validacion ? '✓' : '✗'}`);
    });

    console.log('\n🛡️ Protección contra alucinaciones:');
    console.log(`  • Verificación de datos: ${agente.verificacionDatos.enabled ? 'CONFIGURADA' : 'NO CONFIGURADA'} (solo contra fuentes con conector local; lo demás queda PENDIENTE DE VERIFICACIÓN)`);
    console.log(`  • Múltiples fuentes requeridas (configuración; en la práctica solo Corte Constitucional tiene conector local): ${agente.verificacionDatos.requiereMultiplesFuentes ? 'SÍ' : 'NO'}`);
    console.log(`  • Validar contra fuentes oficiales (solo las que tienen conector local): ${agente.verificacionDatos.validarContraOficial ? 'SÍ' : 'NO'}`);

    console.log('\nAgente configurado. Las consultas verificar, norma y jurisprudencia ejecutan controles con fuentes reales; el análisis abierto lo realiza Claude (use `consulta analisis` o `jac agente`).');
    console.log('═'.repeat(80));
  }

  crearComandoConsulta() {
    const comandoEjemplo = `
╔════════════════════════════════════════════════════════════════════════════╗
║         COMANDO PARA CONSULTAS JURÍDICAS AUTOMATIZADAS                    ║
╚════════════════════════════════════════════════════════════════════════════╝

SINTAXIS:
  node agente-juridico-especializado.js consulta <tipo> "<pregunta>"

TIPOS DE CONSULTA:
  1. jurisprudencia  - Buscar sentencias y jurisprudencia oficial
  2. norma          - Buscar leyes, decretos y resoluciones
  3. analisis       - Analizar un caso contra jurisprudencia
  4. verificar      - Verificar información legal
  5. reporte        - Generar reporte jurídico completo

EJEMPLOS:

1. Buscar jurisprudencia sobre despido sin justa causa:
   node agente-juridico-especializado.js consulta jurisprudencia "despido sin justa causa sentencias corte suprema"

2. Consultar norma sobre contrato de trabajo:
   node agente-juridico-especializado.js consulta norma "código sustantivo del trabajo artículos 1 a 30"

3. Analizar caso específico:
   node agente-juridico-especializado.js consulta analisis "Mi cliente fue despedido sin justa causa. ¿Qué dice la jurisprudencia?"

4. Verificar información legal:
   node agente-juridico-especializado.js consulta verificar "El salario mínimo en Colombia es $1.600.000"

5. Generar reporte completo:
   node agente-juridico-especializado.js consulta reporte "Análisis completo sobre derechos de trabajadores en Colombia"

GARANTÍAS DEL AGENTE (alcance real):
  ✓ Una cita solo queda VERIFICADA si una fuente con conector local la confirma
  ✓ Sin confirmación, la cita queda PENDIENTE DE VERIFICACIÓN (nunca "verificada")
  ✓ Existir no es estar vigente: la vigencia no se determina
  ✗ No verifica hechos, pruebas, términos ni cálculos
  ✗ Corte Suprema, Consejo de Estado, Diario Oficial, Congreso, Supersociedades y DIAN no tienen conector local

FUENTES REGISTRADAS: ${Object.values(this.config.transports).filter(c => c.oficial).length}
  Con conector local: Corte Constitucional (metadatos y relatoría); normas (catálogo de 13, parcial)
  Ejecute 'fuentes' para ver el detalle de cada una.

`;
    console.log(comandoEjemplo);
  }
}

function parseArgs() {
  const args = process.argv.slice(2);
  const result = { command: args[0] };

  for (let i = 1; i < args.length; i++) {
    if (args[i].startsWith('--')) {
      const key = args[i].substring(2);
      const value = args[i + 1];
      if (value && !value.startsWith('--')) {
        result[key] = value;
        i++;
      } else {
        result[key] = true;
      }
    } else {
      result[`arg${i}`] = args[i];
    }
  }
  return result;
}

function printHelp() {
  const agente = new AgentJuridicoEspecializado();
  agente.crearComandoConsulta();
}

async function main() {
  try {
    const args = parseArgs();
    const agente = new AgentJuridicoEspecializado();

    switch (args.command) {
      case 'activar':
        agente.activarAgenteJuridico();
        break;

      case 'fuentes':
        agente.listarFuentesOficiales();
        break;

      case 'consulta': {
        agente.crearComandoConsulta();
        const tipo = args.arg1 || 'no especificado';
        console.log(`\n📝 Tipo de consulta: ${tipo}`);
        if (args.arg2) console.log(`❓ Pregunta: ${args.arg2}`);
        if (tipo === 'jurisprudencia' && args.arg2) {
          const r = spawnSync('python3', ['-m', 'jurisprudencia_col', 'buscar', args.arg2], { stdio: 'inherit' });
          process.exit(r.status === null ? 1 : r.status);
        }
        if (tipo === 'norma' && args.arg2) {
          const r = spawnSync('python3', ['-m', 'normas_col', 'consultar', args.arg2], { stdio: 'inherit' });
          process.exit(r.status === null ? 1 : r.status);
        }
        if (tipo === 'verificar' && args.arg2) {
          const r = spawnSync('python3', ['-m', 'jac', 'consulta', args.arg2], { stdio: 'inherit' });
          process.exit(r.status === null ? 1 : r.status);
        }
        if ((tipo === 'analisis' || tipo === 'reporte') && args.arg2) {
          console.log('\nEl análisis abierto lo hace el agente (Claude), no este comando. Use: jac agente "<consulta>" o /jac-legal-os:jac-agente');
          process.exit(4);
        }
        if (tipo === 'validar-escrito' && args.arg2) {
          const r = spawnSync('python3', ['-m', 'gauntlet_jac', 'validar-escrito', args.arg2], { stdio: 'inherit' });
          process.exit(r.status === null ? 1 : r.status);
        }
        console.log('\n⚠️  El tipo de consulta indicado aún no tiene conector automático; verifique en fuente oficial.');
        break;
      }

      case 'verificar-fuentes': {
        const r = spawnSync('python3', ['-m', 'jurisprudencia_col', 'verificar'], { stdio: 'inherit' });
        process.exit(r.status === null ? 1 : r.status);
      }

      case 'help':
      case '--help':
      case '-h':
        printHelp();
        break;

      default:
        console.error('❌ Comando desconocido. Use: activar, fuentes, consulta, verificar-fuentes, help');
        printHelp();
        process.exit(1);
    }
  } catch (error) {
    console.error('❌ Error:', error.message);
    process.exit(1);
  }
}

if (require.main === module) {
  main();
}

module.exports = { AgentJuridicoEspecializado };
