/*
  MURAL DA ESCOLA — edite este arquivo para publicar avisos e eventos.
  Cada aviso fica entre { } e é separado do próximo por vírgula. Campos:
    tipo:    "evento", "comunicado" ou "urgente"
    titulo:  título do aviso
    texto:   mensagem para as famílias
    data:    data do evento no formato "AAAA-MM-DD" (deixe "" para avisos sem data)

  O site organiza sozinho:
    • eventos com data futura aparecem em "Próximos eventos", do mais próximo ao mais distante;
    • avisos sem data aparecem em "Avisos";
    • eventos cuja data já passou vão para "Já aconteceu", marcados como "Realizado".

  Exemplo:
  {
    tipo: "evento",
    titulo: "Apresentação de fim de ano",
    texto: "Sábado, às 9h, no espaço da escola.",
    data: "2027-12-04"
  },
*/
window.MURAL = [
  {
    tipo: "evento",
    titulo: "Matrículas abertas 2027",
    texto: "As matrículas para 2027 estão abertas. Agende uma visita para conhecer nossa estrutura, nossa proposta pedagógica e tudo o que preparamos com carinho para os nossos pequenos.",
    data: ""
  },
  {
    tipo: "comunicado",
    titulo: "Bem-vindos ao nosso novo espaço!",
    texto: "Desde agosto de 2026 o Girafinhas está em casa nova, na Av. Riacho das Pedras, 568. Agende uma visita e venha conhecer as novas salas e o espaço de brincar.",
    data: ""
  }
];
