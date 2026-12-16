- Ejercicio 1 Punto 1 Tema 4.
	* Abrid una web en la que tengáis cuenta, entrad y mirad en las herramientas de desarrollo (pestaña Aplicación o Almacenamiento) las cookies de ese sitio. Anotad tres nombres y si su valor es legible o un texto aleatorio. ¿Cuál diríais que es el identificador de sesión?

	He elegido la página de Zacatrus:
		- product_data_storage: {} (Es legible)
		- NID: (Entiendo que este es el identificador de sesión, porque tiene varios id, pero este es el que más me cuadra, es un texto aleatorio) CrsDCAES7QIBktb8TxAlO8RrgRZXiZ5I6oQ3UmD66LWmPERSafkTonx_hA0Apho1GU5zekopcoiptmVygpDogLT93ZegtyW_awU3WX4MZ_VMdmnTA0a4xRgZ-V3dcgq5v3d9RZZ8Gawf_nGnJvOMU3VCossxXn5Xo1wpZMgXhSUEK1xTftYASpwkU591c0B2VSes7HeVYQqzolZogXUJInWuP4P8SsTgpA_2kiKpJHNjucLCO6FDp7ad3iGOVEqpkZTMwG4zBDbEIT-Z8je5MIPBWNJXI-p3_rI2GHnx7b5RGcUBZ5px5tf7KxXv65RF1Lo88ZrXsQZ1Xe-1v-EOT19aentTnoKc3-l1unfQo8lb0DGCQkVP9VdHw28Wn_WeI7c-F5b0UmadIPip7HSxIOYadP5NCRoLTkE2w429dX_LGJNhg1dH5zmyfPT0IrYF5Yw3SelF5qvu9rLK6QDMnz619IfwQkhorfU3uzJwI4gDUCDaXSgBMkUBRtaOH7cGM0xcjWrGdLqLuL_vP3Xe86WRkMEG5m5Him97fuLAFLd-8IyMqQrTgapO9RpQAz07Hjm5UBVa5-M1Uh8xMQ0
		- mage-cache-storage: {} (Es legible)

- Ejercicio 2 Punto 1 Tema 4.
	* Clasificad estos datos según la pregunta de la última sección y proponed mecanismo: tema claro/oscuro, cesta de la compra, «he aceptado el aviso de cookies», usuario identificado, última búsqueda realizada, saldo de un monedero.

	Información a añadir:
		- Tema claro/oscuro: legible -> dark-mode: true/false:bool
		- cesta de la compra: legible -> cart: [{Productos que tiene en el carrito}]:list[dict]
		- «he aceptado el aviso de cookies»: legible -> cookies-accepted: true/false:bool
		- usuario identificado: no legible -> id: 'token  de id encriptado':str
		- última búsqueda realizada: legible -> last-search: 'última búsqueda':str
		- saldo de un monedero: legible -> wallet: 'saldo en monedero':int

- Ejercicio 3 Punto 1 Tema 4.
	* Explicad en tres líneas por qué una variable global en views.py no sirve para recordar los favoritos de cada visitante. Usad lo que sabéis de la sesión 6 de T3.

	Porque cuando se cambie de navegador o se cierre y se abre el programa, se ejecuta de nuevo con los datos que le lleguen y se pierden todos los datos locales como son la variable global en views.py, en cambio en cookies o en una petición a la BBDD, siempre tendremos ese dato a mano.

- Ejercicio 2 Punto 2 Tema 4.
	* Quitad max_age de la cookie barrio, elegid un barrio y cerrad el navegador por completo. ¿Sigue ahí al volver? Mirad la columna de caducidad en las herramientas de desarrollo antes y después, y restaurad el max_age.

	No sigue, y cuando miro el tiempo que expira es para la sesión solo.

- Ejercicio 3 Punto 2 Tema 4.
	* Desde la consola de JavaScript del navegador ejecutad document.cookie. ¿Aparece barrio? ¿Y csrftoken? Explicad la diferencia con la tabla de atributos.

	Aparece solo el csrftoken, porque barrio lo hemos setteado con httponly, entonces no es accesible desde JavaScript.

- Ejercicio 4 Punto 3 Tema 4.
	* Con curl, enviad a /favoritos/ una cookie sessionid=inventado. ¿Qué responde? ¿Qué diferencia hay con lo que pasaba al inventar la cookie barrio?

	curl -i --cookie "sessionid=inventado" http://127.0.0.1:8000/favoritos/
	Responde la página de favoritos sin ningún favorito ya que no encuentra la sessionid. La diferencia es que barrio es una cookie normal, entonces si se altera su valor, puede modificar el programa, pero la sessionid, como no se encuentra, Django crea una nueva sencillamente.
