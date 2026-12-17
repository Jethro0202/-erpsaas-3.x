<?php
use App\Http\Controllers\AccountingAiController;
use Illuminate\Support\Facades\Route;
Route::middleware(['auth','tenant','throttle:30,1'])
  ->post('/accounting-ai/process', [AccountingAiController::class,'store'])
  ->name('accounting-ai.process');
