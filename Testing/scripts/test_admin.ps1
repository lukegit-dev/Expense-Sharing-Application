$url = "http://127.0.0.1:5000"

# Test 1: Create User
Write-Host "`nTest 1: Create User"
Write-Host "Function: add_user()"

$data = @{
    session_id = $session
    name = "Test User"
    username = "testuser"
    email = "test@example.com"
    password = "Password123"
    type = "standard"
    user_status = "enabled"
} | ConvertTo-Json

Write-Host "Input: $data"
Write-Host "Expected Outcome: New user added to database"

try {
    $response = Invoke-RestMethod `
        -Uri "$url/backend/users/create" `
        -Method POST `
        -ContentType "application/json" `
        -Body $data

    if ($response.status -eq "success") {
        Write-Host "PASS: Expected outcome" -ForegroundColor Green
        $userId = $response.user_id
    } else {
        Write-Host "FAIL: Unexpected outcome" -ForegroundColor Red
    }

    Write-Host "Actual Outcome: $($response | ConvertTo-Json)"
} catch {
    Write-Host "FAIL: $($_.ErrorDetails.Message)" -ForegroundColor Red
}


# Test 2: Create Duplicate User
Write-Host "`nTest 2: Create Duplicate User"
Write-Host "Function: add_user()"
Write-Host "Input: $data"
Write-Host "Before: User already exists"
Write-Host "Expected Outcome: HTTP 400 - Duplicate user rejected"

try {
    $response = Invoke-RestMethod `
        -Uri "$url/backend/users/create" `
        -Method POST `
        -ContentType "application/json" `
        -Body $data

    Write-Host "FAIL: Duplicate user accepted" -ForegroundColor Red
    Write-Host "Actual Outcome: $($response | ConvertTo-Json)"
} catch {
    if ([int]$_.Exception.Response.StatusCode -eq 400) {
        Write-Host "PASS: Duplicate user rejected" -ForegroundColor Green
    } else {
        Write-Host "FAIL: Unexpected outcome" -ForegroundColor Red
    }

    Write-Host "Actual Outcome: $($_.ErrorDetails.Message)"
}


# Test 3: Retrieve User
Write-Host "`nTest 3: Retrieve User"
Write-Host "Function: find_user()"
Write-Host "Input: User ID $userId"
Write-Host "Expected Outcome: Test User returned"

$response = Invoke-RestMethod `
    -Uri "$url/backend/users/get?session_id=$session&user_id=$userId"

if ($response.user.Name -eq "Test User") {
    Write-Host "PASS" -ForegroundColor Green
} else {
    Write-Host "FAIL" -ForegroundColor Red
}

Write-Host "Actual Outcome: $($response | ConvertTo-Json -Depth 5)"