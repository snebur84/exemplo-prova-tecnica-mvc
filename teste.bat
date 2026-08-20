@echo off
chcp 65001 > nul
set URL=http://127.0.0.1:5000

echo ===================================
echo   TESTANDO API FLASK DE VEICULOS
echo ===================================
echo.

echo 1. Listar todos os veiculos (GET /)
curl -s -X GET %URL%/
echo.
echo -----------------------------------

echo 2. Listar veiculos com filtro de modelo (GET /veiculos?modelo=a)
curl -s -X GET "%URL%/veiculos?modelo=a"
echo.
echo -----------------------------------

echo 3. Buscar veiculo por ID valido (GET /veiculos/1)
curl -s -X GET %URL%/veiculos/1
echo.
echo -----------------------------------

echo 4. Buscar veiculo por ID inexistente [Esperado 404] (GET /veiculos/999)
curl -s -X GET %URL%/veiculos/999
echo.
echo -----------------------------------

echo 5. Cadastrar novo veiculo (POST /veiculos)
curl -s -X POST %URL%/veiculos ^
  -H "Content-Type: application/json" ^
  -d "{\"modelo\": \"Civic\", \"placa\": \"ABC-1234\", \"categoria\": \"Sedan\", \"valor_diaria\": 150.0}"
echo.
echo -----------------------------------

echo 6. Testar cadastro com placa duplicada [Esperado 400] (POST /veiculos)
curl -s -X POST %URL%/veiculos ^
  -H "Content-Type: application/json" ^
  -d "{\"modelo\": \"Corolla\", \"placa\": \"ABC-1234\", \"categoria\": \"Sedan\", \"valor_diaria\": 160.0}"
echo.
echo -----------------------------------

echo 7. Atualizar dados do veiculo 1 (PUT /veiculos/1)
curl -s -X PUT %URL%/veiculos/1 ^
  -H "Content-Type: application/json" ^
  -d "{\"valor_diaria\": 200.0, \"categoria\": \"Premium\"}"
echo.
echo -----------------------------------

echo 8. Alternar disponibilidade do veiculo 1 (PATCH /veiculos/1/disponibilidade)
curl -s -X PATCH %URL%/veiculos/1/disponibilidade
echo.
echo -----------------------------------

echo 9. Listar apenas veiculos disponiveis (GET /disponiveis)
curl -s -X GET %URL%/disponiveis
echo.
echo -----------------------------------

echo 10. Obter estatisticas da frota (GET /estatisticas)
curl -s -X GET %URL%/estatisticas
echo.
echo -----------------------------------

echo 11. Excluir veiculo de ID 1 (DELETE /veiculos/1)
curl -s -X DELETE %URL%/veiculos/1
echo.
echo -----------------------------------

echo Testes concluidos.
pause