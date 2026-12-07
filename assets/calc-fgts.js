/* Calculadora de FGTS e multa, valores estimados.
   Regras: Lei 8.036/1990, arts. 15, 18, §§ 1º e 2º, 20, I, 20-A, § 2º, II, e 20-D, § 7º; CLT, art. 484-A. */
(function () {
  'use strict';
  var f = document.getElementById('calc-fgts');
  if (!f) return;
  var saida = document.getElementById('resultado');
  function num(v) { v = String(v || '').trim().replace(/[R$\s]/g, ''); if (v.indexOf(',') >= 0) v = v.replace(/\./g, '').replace(',', '.'); return parseFloat(v); }
  function brl(n) { return n.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' }); }
  f.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var t = f.tipo.value, aniv = f.modalidade.value === 'aniversario';
    var dep = num(f.depositos.value), sal = num(f.salario.value), meses = num(f.meses.value), saldo = num(f.saldo.value);
    var estimado = false;
    if (!(dep > 0)) {
      if (!(sal > 0) || !(meses > 0)) { saida.innerHTML = '<p class="calc-erro">Informe o total depositado ou, para estimar, o salário e os meses de empresa.</p>'; saida.hidden = false; return; }
      dep = sal * 0.08 * meses * (1 + 1 / 12); estimado = true; // 8% do salário e do 13º
    }
    if (!(saldo >= 0)) saldo = dep;
    var pct = { sem_justa: 40, reciproca: 20, acordo: 20, pedido: 0, justa: 0 }[t];
    var multa = dep * pct / 100;
    var parte = { sem_justa: 1, reciproca: 1, acordo: 0.8, pedido: 0, justa: 0 }[t];
    var saque = aniv ? 0 : saldo * parte;
    var linhas = '<tr><td>Depósitos do contrato' + (estimado ? '<small>estimativa: 8% do salário por mês e do 13º, sem correção nem juros</small>' : '') + '<small class="calc-base">Lei 8.036/1990, art. 15</small></td><td>' + brl(dep) + '</td></tr>' +
      '<tr><td>Multa de ' + pct + '%<small class="calc-base">' + (t === 'acordo' ? 'CLT, art. 484-A, I, b' : 'Lei 8.036/1990, art. 18') + '</small></td><td>' + brl(multa) + '</td></tr>' +
      '<tr><td>Saque do saldo' + (aniv && parte ? '<small>no saque-aniversário, o saldo não é sacado na demissão</small>' : '') + (t === 'acordo' && !aniv ? '<small>até 80% do saldo</small>' : '') + '<small class="calc-base">' + (aniv ? 'Lei 8.036/1990, art. 20-A, § 2º, II' : t === 'acordo' ? 'CLT, art. 484-A, § 1º' : 'Lei 8.036/1990, art. 20') + '</small></td><td>' + brl(saque) + '</td></tr>';
    var nota = { sem_justa: 'Há também seguro-desemprego, se cumpridos os requisitos.', acordo: 'Na demissão por acordo, não há seguro-desemprego.',
      reciproca: 'A culpa recíproca e a força maior dependem de reconhecimento pela Justiça do Trabalho.', pedido: 'Quem pede demissão não recebe multa nem saca o FGTS por esse motivo.',
      justa: 'Na justa causa não há multa nem saque. A justa causa pode ser contestada se a falta não for provada.' }[t];
    saida.innerHTML = '<h2>Estimativa do seu FGTS</h2><table class="calc-tabela"><tbody>' + linhas + '</tbody><tfoot><tr><th>Multa + saque estimados</th><th>' + brl(multa + saque) + '</th></tr></tfoot></table>' +
      '<p class="calc-nota">' + nota + ' A multa é calculada sobre todos os depósitos do contrato, com correção e juros, mesmo que parte já tenha sido sacada.</p>' +
      '<p class="calc-aviso">Estimativa informativa. O valor certo está no extrato do FGTS; depósito que falta pode ser cobrado da empresa.</p>';
    saida.hidden = false;
    saida.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });
})();
