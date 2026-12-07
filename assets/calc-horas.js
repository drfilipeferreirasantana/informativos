/* Calculadora de horas extras, valores brutos estimados.
   Regras: Constituição, art. 7º, XVI (adicional mínimo de 50%); EC 141/2026, art. 6º;
   Decreto 13.173/2026, art. 5º (divisores 210 e 200; prevalece o menor, mais favorável). */
(function () {
  'use strict';
  var f = document.getElementById('calc-horas');
  if (!f) return;
  var saida = document.getElementById('resultado');
  var linhaDiv = document.getElementById('linha-divisor');
  function num(v) { v = String(v || '').trim().replace(/[R$\s]/g, ''); if (v.indexOf(',') >= 0) v = v.replace(/\./g, '').replace(',', '.'); return parseFloat(v); }
  function brl(n) { return n.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' }); }
  f.divisor.addEventListener('change', function () { linhaDiv.hidden = f.divisor.value !== 'outro'; });
  f.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var sal = num(f.salario.value), horas = num(f.horas.value), ad = +f.adicional.value;
    var div = f.divisor.value === 'outro' ? num(f.outro.value) : +f.divisor.value;
    var erro = !(sal > 0) ? 'Informe o salário mensal.' : !(horas > 0) ? 'Informe as horas extras do mês.'
      : !(div > 0) ? 'Informe o divisor.' : (f.divisor.value === 'outro' && div > 210) ? 'O divisor da convenção ou do contrato deve ser menor que 210; se não for, use o da jornada.' : '';
    if (erro) { saida.innerHTML = '<p class="calc-erro">' + erro + '</p>'; saida.hidden = false; return; }
    var hora = sal / div, extra = hora * (1 + ad / 100), total = extra * horas;
    saida.innerHTML = '<h2>Estimativa das suas horas extras</h2>' +
      '<table class="calc-tabela"><tbody>' +
      '<tr><td>Valor da hora normal<small class="calc-base">salário ÷ divisor ' + div + '</small></td><td>' + brl(hora) + '</td></tr>' +
      '<tr><td>Valor da hora extra<small class="calc-base">hora normal + ' + ad + '%</small></td><td>' + brl(extra) + '</td></tr>' +
      '<tr><td>Horas extras no mês</td><td>' + horas.toLocaleString('pt-BR') + '</td></tr>' +
      '</tbody><tfoot><tr><th>Total bruto estimado no mês</th><th>' + brl(total) + '</th></tr></tfoot></table>' +
      '<p class="calc-nota">Em regra, são no máximo 2 horas extras por dia (CLT, art. 59). Hora compensada no banco de horas dentro do prazo não é paga como extra.</p>' +
      '<p class="calc-aviso">Estimativa informativa, antes de INSS e Imposto de Renda. Adicionais, comissões, o reflexo nas outras verbas e as horas registradas no ponto mudam o resultado, e cada caso depende dos documentos.</p>';
    saida.hidden = false;
    saida.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });
})();
