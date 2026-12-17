<?php
namespace App\Services;
use Illuminate\Support\Facades\Http;
class AccountingAiClient {
  // Calls the private Python accounting-ai service. Token from env only.
  public function process(array $payload): array {
    $res = Http::withToken(config('services.accounting_ai.token'))
      ->timeout(30)->retry(2, 500)
      ->post(config('services.accounting_ai.url').'/process', $payload);
    $res->throw();
    return $res->json(); // {agent1, agent2, agent3:{decision,risk_score,findings}}
  }
}
