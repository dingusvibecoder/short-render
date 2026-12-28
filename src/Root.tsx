import React from 'react';
import {Composition} from 'remotion';
import {Router} from './router/Full';
export const Root: React.FC = () => <Composition id="Router" component={Router} width={1080} height={1920} fps={30} durationInFrames={1006} />;
