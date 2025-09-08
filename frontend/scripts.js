// API Base URL
const API_URL = 'http://localhost:8000';

// Cache de dados
let alunosCache = [];
let turmasCache = [];

// Elementos do DOM
const alunosTable = document.getElementById('alunosTable');
const searchInput = document.getElementById('searchInput');
const turmaFilter = document.getElementById('turmaFilter');
const statusFilter = document.getElementById('statusFilter');
const sortSelect = document.getElementById('sortSelect');
const newAlunoBtn = document.getElementById('newAlunoBtn');
const newMatriculaBtn = document.getElementById('newMatriculaBtn');
const exportBtn = document.getElementById('exportBtn');

// Event Listeners
document.addEventListener('DOMContentLoaded', initialize);
searchInput.addEventListener('input', filterAlunos);
turmaFilter.addEventListener('change', filterAlunos);
statusFilter.addEventListener('change', filterAlunos);
sortSelect.addEventListener('change', filterAlunos);
newAlunoBtn.addEventListener('click', () => openModal('novoAlunoModal'));
newMatriculaBtn.addEventListener('click', () => openModal('novaMatriculaModal'));
exportBtn.addEventListener('click', exportData);

document.getElementById('novoAlunoForm').addEventListener('submit', handleNovoAluno);
document.getElementById('novaMatriculaForm').addEventListener('submit', handleNovaMatricula);

// Inicialização
async function initialize() {
    await Promise.all([
        loadTurmas(),
        loadAlunos()
    ]);
    
    populateFilters();
}

// Funções de carregamento de dados
async function loadAlunos() {
    try {
        const response = await fetch(`${API_URL}/alunos`);
        alunosCache = await response.json();
        renderAlunos(alunosCache);
    } catch (error) {
        showFeedback('Erro ao carregar alunos', 'error');
    }
}

async function loadTurmas() {
    try {
        const response = await fetch(`${API_URL}/turmas`);
        turmasCache = await response.json();
        populateTurmasSelect();
    } catch (error) {
        showFeedback('Erro ao carregar turmas', 'error');
    }
}

// Funções de renderização
function renderAlunos(alunos) {
    alunosTable.innerHTML = alunos.map(aluno => `
        <tr>
            <td>${aluno.nome}</td>
            <td>${formatDate(aluno.data_nascimento)}</td>
            <td>${aluno.email || '-'}</td>
            <td>${aluno.status}</td>
            <td>${getTurmaNome(aluno.turma_id)}</td>
            <td>
                <button onclick="handleDeleteAluno(${aluno.id})" class="btn" aria-label="Excluir ${aluno.nome}">
                    Excluir
                </button>
            </td>
        </tr>
    `).join('');
}

function populateFilters() {
    // Populate turma filter
    turmaFilter.innerHTML = '<option value="">Todas as turmas</option>' +
        turmasCache.map(turma => 
            `<option value="${turma.id}">${turma.nome}</option>`
        ).join('');
}

function populateTurmasSelect() {
    const turmaSelects = document.querySelectorAll('#turmaSelect');
    const options = '<option value="">Selecione uma turma</option>' +
        turmasCache.map(turma => 
            `<option value="${turma.id}">${turma.nome}</option>`
        ).join('');
    
    turmaSelects.forEach(select => select.innerHTML = options);
}

// Handlers
async function handleNovoAluno(event) {
    event.preventDefault();
    
    const nome = document.getElementById('nome').value;
    const dataNascimento = document.getElementById('dataNascimento').value;
    const email = document.getElementById('email').value;
    
    try {
        const response = await fetch(`${API_URL}/alunos`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                nome,
                data_nascimento: dataNascimento,
                email: email || null,
                status: 'inativo'
            })
        });
        
        if (!response.ok) throw new Error('Erro ao criar aluno');
        
        await loadAlunos();
        closeModal('novoAlunoModal');
        showFeedback('Aluno criado com sucesso!', 'success');
        event.target.reset();
    } catch (error) {
        showFeedback('Erro ao criar aluno', 'error');
    }
}

async function handleNovaMatricula(event) {
    event.preventDefault();
    
    const alunoId = document.getElementById('alunoSelect').value;
    const turmaId = document.getElementById('turmaSelect').value;
    
    try {
        const response = await fetch(`${API_URL}/matriculas`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                aluno_id: parseInt(alunoId),
                turma_id: parseInt(turmaId)
            })
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Erro ao realizar matrícula');
        }
        
        await loadAlunos();
        closeModal('novaMatriculaModal');
        showFeedback('Matrícula realizada com sucesso!', 'success');
        event.target.reset();
    } catch (error) {
        showFeedback(error.message, 'error');
    }
}

async function handleDeleteAluno(id) {
    if (!confirm('Tem certeza que deseja excluir este aluno?')) return;
    
    try {
        const response = await fetch(`${API_URL}/alunos/${id}`, {
            method: 'DELETE'
        });
        
        if (!response.ok) throw new Error('Erro ao excluir aluno');
        
        await loadAlunos();
        showFeedback('Aluno excluído com sucesso!', 'success');
    } catch (error) {
        showFeedback('Erro ao excluir aluno', 'error');
    }
}

// Funções de filtro e ordenação
function filterAlunos() {
    let filteredAlunos = [...alunosCache];
    
    // Filtro por texto
    const searchTerm = searchInput.value.toLowerCase();
    if (searchTerm) {
        filteredAlunos = filteredAlunos.filter(aluno => 
            aluno.nome.toLowerCase().includes(searchTerm)
        );
    }
    
    // Filtro por turma
    const turmaId = turmaFilter.value;
    if (turmaId) {
        filteredAlunos = filteredAlunos.filter(aluno => 
            aluno.turma_id === parseInt(turmaId)
        );
    }
    
    // Filtro por status
    const status = statusFilter.value;
    if (status) {
        filteredAlunos = filteredAlunos.filter(aluno => 
            aluno.status === status
        );
    }
    
    // Ordenação
    const sortBy = sortSelect.value;
    filteredAlunos.sort((a, b) => {
        if (sortBy === 'nome') {
            return a.nome.localeCompare(b.nome);
        } else if (sortBy === 'idade') {
            return new Date(b.data_nascimento) - new Date(a.data_nascimento);
        }
        return 0;
    });
    
    renderAlunos(filteredAlunos);
}

// Funções de exportação
function exportData() {
    const format = prompt('Escolha o formato de exportação (csv ou json):');
    if (!format) return;
    
    if (format.toLowerCase() === 'csv') {
        exportCSV();
    } else if (format.toLowerCase() === 'json') {
        exportJSON();
    } else {
        showFeedback('Formato inválido', 'error');
    }
}

function exportCSV() {
    const headers = ['Nome', 'Data de Nascimento', 'Email', 'Status', 'Turma'];
    const csvContent = [
        headers.join(','),
        ...alunosCache.map(aluno => [
            aluno.nome,
            aluno.data_nascimento,
            aluno.email || '',
            aluno.status,
            getTurmaNome(aluno.turma_id)
        ].join(','))
    ].join('\n');
    
    downloadFile(csvContent, 'alunos.csv', 'text/csv');
}

function exportJSON() {
    const jsonContent = JSON.stringify(alunosCache, null, 2);
    downloadFile(jsonContent, 'alunos.json', 'application/json');
}

// Funções utilitárias
function getTurmaNome(turmaId) {
    const turma = turmasCache.find(t => t.id === turmaId);
    return turma ? turma.nome : '-';
}

function formatDate(dateString) {
    return new Date(dateString).toLocaleDateString('pt-BR');
}

function openModal(modalId) {
    const modal = document.getElementById(modalId);
    modal.style.display = 'block';
}

function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    modal.style.display = 'none';
}

function showFeedback(message, type) {
    const feedback = document.getElementById('feedback');
    feedback.textContent = message;
    feedback.className = `feedback ${type}`;
    feedback.style.display = 'block';
    
    setTimeout(() => {
        feedback.style.display = 'none';
    }, 3000);
}

function downloadFile(content, filename, contentType) {
    const blob = new Blob([content], { type: contentType });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
}
