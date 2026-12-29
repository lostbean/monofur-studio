const byId = id => document.getElementById(id)
const sample = byId('sample')
const defaults = sample.defaultValue
const controls = document.querySelector('.controls')
const size = byId('size')
if (window.innerWidth < 600) size.value = 19
function update() {
  byId('w').value = byId('weight').value
  byId('z').value = size.value + 'px'
  Object.assign(sample.style, {
    fontWeight: byId('weight').value,
    fontSize: size.value + 'px',
    fontStyle: byId('italic').checked ? 'italic' : 'normal',
    fontFeatureSettings: '"dlig" ' + Number(byId('lig').checked) + ', "zero" ' + Number(byId('zero').checked)
  })
  sample.style.height = 'auto'
  sample.style.height = Math.min(sample.scrollHeight + 3, 620) + 'px'
}
controls.addEventListener('input', update)
sample.addEventListener('input', update)
window.addEventListener('resize', update)
byId('reset').onclick = () => {
  sample.value = defaults
  update()
}
byId('theme').onclick = event => {
  const dark = document.body.classList.toggle('dark')
  event.currentTarget.textContent = dark ? 'Light mode' : 'Dark mode'
}
for (let weight = 200; weight <= 700; weight += 100) {
  const row = document.createElement('div')
  row.className = 'row'
  row.style.fontWeight = weight
  row.innerHTML = '<span>' + weight + '</span> Monofur <i>Studio 0123</i>'
  byId('scale').append(row)
}
update()
document.fonts.ready.then(update)
