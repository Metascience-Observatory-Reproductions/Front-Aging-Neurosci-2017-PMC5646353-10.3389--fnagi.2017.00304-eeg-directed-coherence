% Regenerate all 46 t-values in Table 3 of PMC5646353 (Front Aging Neurosci 2017; 9: 304).
% Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same Mersenne Twister state is loaded from
% mt19937_seed5489_state.txt (624 state words plus the position word, as Octave expects); the first
% two draws are then 0.8147 and 0.9058, MATLAB's well-known first values.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
u = rand(46, 1);
t_gen = -7.1 - 7.2 * u;  % Table 3 column "t-value", rows 1-46

fid = fopen('table3.csv', 'r');
fgetl(fid);  % header
C = textscan(fid, '%s %d %d %f %s', 'Delimiter', ',');
fclose(fid);
freq = C{1}; src = C{2}; dir_ = C{3}; t_pub = C{4}; pval = C{5};

printf_ = @(varargin) fprintf(varargin{:});
printf_('first two uniform draws: %.4f %.4f\n\n', u(1), u(2));
printf_('%3s | %-5s | %3s | %3s | %-5s | %19s\n', 'row', 'Freq.', 'Src', 'Dir', 'p-val', 't-value (pub / gen)');
for i = 1:46
  printf_('%3d | %-5s | %3d | %3d | %-5s | %8.2f %8.2f\n', i, freq{i}, src(i), dir_(i), pval{i}, ...
          t_pub(i), t_gen(i));
end
ok = round(100 * t_gen) == round(100 * t_pub);
printf_('\n%d of %d published cells in Table 3 (column ''t-value'') reproduced exactly at 2 decimals.\n', ...
        nnz(ok), numel(ok));
if nnz(ok) ~= numel(ok)
  exit(1);
end
